import os
import asyncio
from helpers import setup_env
from google.adk.agents import SequentialAgent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.runners import InMemoryRunner

# Setup environment variables
setup_env()

# Load environment variables
host = os.getenv("AGENT_HOST")
policy_port = os.getenv("POLICY_AGENT_PORT")
research_port = os.getenv("RESEARCH_AGENT_PORT")

# Initialize agents
policy_agent = RemoteA2aAgent(
    name="policy_agent",
    agent_card=f"http://{host}:{policy_port}",
)
print("\tℹ️", f"{policy_agent.name} initialized")

health_research_agent = RemoteA2aAgent(
    name="health_research_agent",
    agent_card=f"http://{host}:{research_port}",
)
print("\tℹ️", f"{health_research_agent.name} initialized")

# Root agent with sequential workflow
root_agent = SequentialAgent(
    name="root_agent",
    description="Healthcare Routing Agent",
    sub_agents=[
        health_research_agent,
        policy_agent,
    ],
)
print("\tℹ️", f"{root_agent.name} initialized")

# Prompt to run
prompt = "How can I get mental health therapy?"
print("Running Healthcare Workflow Agent")

# Runner execution
runner = InMemoryRunner(root_agent)

async def main():
    # Await the coroutine to get the list of events
    events = await runner.run_debug(prompt, quiet=True)
    for event in events:
        if event.is_final_response() and event.content:
            print(event.content.parts[0].text)

if __name__ == "__main__":
    asyncio.run(main())