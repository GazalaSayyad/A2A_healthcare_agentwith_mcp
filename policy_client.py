import os
import asyncio
import httpx
from a2a.client import Client, ClientConfig, ClientFactory, create_text_message_object
from a2a.types import Message, Task
from a2a.utils.message import get_message_text
from helpers import setup_env

async def run_policy_query():
    setup_env()
    
    # Ensure these match your server settings
    host = os.getenv("AGENT_HOST", "localhost")
    port = os.getenv("POLICY_AGENT_PORT", "9999") 
    url = f"http://{host}:{port}"
    
    prompt = "How much would I pay for mental health therapy?"

    print(f"Connecting to Agent at {url}...")

    async with httpx.AsyncClient(timeout=100.0) as httpx_client:
        try:
            # 1. Handshake with the server
            client: Client = await ClientFactory.connect(
                url,
                client_config=ClientConfig(httpx_client=httpx_client),
            )

            # 2. Get the Agent Card (Discovery)
            card = await client.get_card()
            print(f"Successfully connected to: {card.name}")

            # 3. Send the message
            print(f"Sending prompt: {prompt}")
            message = create_text_message_object(content=prompt)
            responses = client.send_message(message)

            # 4. Process the stream of events
            text_content = ""
            async for response in responses:
                if isinstance(response, Message):
                    text_content = get_message_text(response)
                elif isinstance(response, tuple):
                    # In some A2A versions, the result is in the task artifact
                    task: Task = response[0]
                    if task.artifacts:
                        text_content = get_message_text(task.artifacts[0])

            print("\n" + "="*20)
            print(f"AGENT RESPONSE:\n{text_content}")
            print("="*20)

        except Exception as e:
            print(f"Client Error: {e}")

if __name__ == "__main__":
    asyncio.run(run_policy_query())