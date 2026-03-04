# A2A Healthcare Agents Repository

This repository demonstrates a comprehensive *Agent-to-Agent* (A2A) architecture for a healthcare system using multiple frameworks and patterns. It showcases how different agent implementations (with and without frameworks) can communicate, coordinate, and collaborate through standardized protocols.

The system includes:
- **Basic Q&A Agents** - Answer insurance policy questions without frameworks
- **A2A SDK-based agents** - Communicate via HTTP using the A2A protocol  
- **ADK-based agents** - Integrate Google Gemini and search tools
- **LangGraph-based agents** - Consume MCP servers (LangChain)
- **BeeAI agents** - Orchestrate everything agentic-ally

---

## 📁 Repository Structure

```
├── a2a_healthcare_agent.py        # BeeAI Healthcare Concierge (Main Orchestrator)
├── a2a_healthcare_client.py       # Client for healthcare concierge agent
├── a2a_policy_agent.py            # A2A Policy Agent Server (A2A SDK, No Framework)
├── a2a_provider_agent.py          # A2A Provider Agent (calls MCP server)
├── a2a_research_agent.py          # ADK Research Agent (Gemini + Google Search)
├── adk_sequential_agent.py        # ADK Sequential Agent (connects Policy + Research)
├── policy_agent.py                # Basic Q&A Agent for Insurance Policies
├── policy_client.py               # A2A Client for Policy Agent (A2A SDK)
├── mcp_server.py                  # MCP Server for provider data
├── helpers.py                     # Utility functions (env loader, display helpers)
├── data/                          # Supporting data files
│   └── doctors.json               # Provider database for `mcp_server`
└── testing/
    └── check.py                   # Quick LLM connectivity check
```

---

## 🧠 Agent Types & Architecture

### 1. Basic Question Answering Agent (No Framework)
**File:** [policy_agent.py](policy_agent.py)

A standalone agent that answers questions about insurance policies by parsing policy documents. This demonstrates basic Q&A capabilities without any framework overhead.

- **Technology:** Pure Python with LLM calls
- **Use Case:** Simple document-based question answering
- **How it works:** Reads policy documents and answers user questions

---

### 2. Insurance Policy Agent (A2A Server with A2A SDK)
**Files:** [a2a_policy_agent.py](a2a_policy_agent.py) (Server) | [policy_client.py](policy_client.py) (Client)

An A2A Server built with the A2A SDK that demonstrates how to build a standalone agent without using higher-level frameworks. The accompanying client shows how to communicate with A2A agents.

- **Technology:** A2A SDK (no framework overhead)
- **Communication:** HTTP-based A2A protocol
- **Purpose:** Shows the fundamental A2A patterns and SDK capabilities
- **Key Feature:** Demonstrates A2A service architecture from first principles

---

### 3. Health Research Agent (ADK with Google Gemini & Search)
**File:** [a2a_research_agent.py](a2a_research_agent.py)

An ADK-based agent that answers health-related questions by leveraging Google Gemini with the Google Search tool. Exposes its capabilities via A2A.

- **Technology:** ADK (Agent Development Kit), Google Gemini, Google Search tool
- **Communication:** A2A (exposed as service)
- **Purpose:** Web-based health research and information gathering
- **Key Feature:** Tool integration for real-time web search

---

### 4. Sequential Agent (ADK SequentialAgent)
**File:** [adk_sequential_agent.py](adk_sequential_agent.py)

An ADK-based sequential agent that connects the Policy Agent and Health Research Agent in sequence. Demonstrates consumer-side agent composition using ADK.

- **Technology:** ADK SequentialAgent
- **Communication:** A2A (consuming other agents)
- **Purpose:** Orchestrate multiple A2A agents in a linear workflow
- **Key Feature:** Shows how to consume A2A agents from ADK

---

### 5. Healthcare Provider Agent (MCP Server Integration with LangGraph)
**Files:** [a2a_provider_agent.py](a2a_provider_agent.py) (A2A Agent) | [mcp_server.py](mcp_server.py) (MCP Server)

An A2A Agent built with LangChain/LangGraph that calls an MCP Server for provider data. Demonstrates tool integration and MCP consumption.

- **Technology:** LangChain/LangGraph, MCP (Model Context Protocol)
- **Communication:** A2A (externally) + stdio (internal MCP calls)
- **Purpose:** Look up healthcare providers using structured data
- **MCP Server:** [mcp_server.py](mcp_server.py) serves provider information from [data/doctors.json](data/doctors.json)
- **Key Feature:** Shows how to integrate MCP tools into agents

---

### 6. Healthcare Concierge Agent (BeeAI Full Orchestrator)
**Files:** [a2a_healthcare_agent.py](a2a_healthcare_agent.py) (Agent) | [a2a_healthcare_client.py](a2a_healthcare_client.py) (Client)

The main orchestrator agent built with BeeAI that intelligently routes user queries to all specialized agents. Demonstrates agentic orchestration using BeeAI's Requirements framework.

- **Technology:** BeeAI framework with built-in A2A support
- **Communication:** A2A (consuming all other agents)
- **Purpose:** General-purpose healthcare queries routed to appropriate specialists
- **Key Feature:** Agentic decision-making on which agents to call
- **Routing Logic:** Intelligently determines which agents (Policy, Research, Provider) are needed

---

## 🏗️ System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                  Healthcare Concierge                       │
│              (BeeAI Orchestrator Agent)                     │
│         [a2a_healthcare_agent.py]                           │
└────┬────────────┬─────────────────────┬────────────────────┘
     │            │                     │
     ▼            ▼                     ▼
┌──────────┐  ┌──────────┐      ┌──────────────┐
│  Policy  │  │Research  │      │ Provider     │
│  Agent   │  │  Agent   │      │  Agent       │
│(A2A SDK) │  │  (ADK)   │      │(LangGraph)   │
└────┬─────┘  └────┬─────┘      └────┬─────────┘
     │             │                 │
     │        (Tool: Google Search)   │(Tool: MCP)
     │                                │
     │                          ┌─────▼────────┐
     │                          │ MCP Server   │
     │                          │ (Provider    │
     │                          │  Data)       │
     │                          └──────────────┘

Sequential Agent (ADK):
┌─────────────────────────────────────┐
│   Sequential Agent                  │
│   (Chains Policy + Research)         │
└─────────────────────────────────────┘
```

---

## 🛠️ Getting Started

### 1. Prerequisites

- Python 3.11+
- `pip` or `uv` for package management
- Google API key for Gemini and Search (stored in `.env`)
- LLM access (Google Gemini recommended)

### 2. Environment Variables

Create a `.env` file in the project root:

```
# LLM Configuration
GOOGLE_API_KEY=<your-google-api-key>
LLM_MODEL=gemini-2.0-flash

# Network Configuration
AGENT_HOST=localhost
POLICY_AGENT_PORT=9999
RESEARCH_AGENT_PORT=9980
PROVIDER_AGENT_PORT=9970
HEALTHCARE_AGENT_PORT=9960

# Optional: LangChain tracing
LANGCHAIN_TRACING_V2=false
```

### 3. Install Dependencies

Dependencies are managed through `pyproject.toml`. You can install them using standard tooling:

```powershell
# Using uv (recommended, picks up pyproject.toml)
uv sync

# Or with pip via PEP 517 build/install
python -m pip install .
```

Typical dependencies (declared in `pyproject.toml`):
- `a2a-framework` – A2A SDK for agent communication
- `google-adk` – Agent Development Kit
- `google-genai` – Google Gemini API
- `langgraph` – LangGraph for agent orchestration
- `beeai-framework` – BeeAI framework
- `mcp` – Model Context Protocol
- `uvicorn` – ASGI server
- `fastapi` – Web framework
- `python-dotenv` – Environment management

### 4. Running the System

Start each agent in separate terminal windows:

```powershell
# Terminal 1: Policy Agent (Basic Q&A with A2A SDK)
uv run a2a_policy_agent.py

# Terminal 2: Research Agent (ADK with Google Search)
uv run a2a_research_agent.py

# Terminal 3: Provider Agent (LangGraph with MCP)
# This starts the MCP server automatically
uv run a2a_provider_agent.py

# Terminal 4: Main Healthcare Concierge (BeeAI Orchestrator)
uv run a2a_healthcare_agent.py

# Terminal 5: Sequential Agent (Optional - ADK consumer)
uv run adk_sequential_agent.py
```

All agents expose A2A HTTP endpoints. The healthcare concierge is the main entry point.

### 5. Testing

```powershell
# Test a specific agent
uv run policy_client.py

# Test the full healthcare concierge
uv run a2a_healthcare_client.py

# Verify LLM connectivity
uv run testing/check.py
```

---

## 📋 Agent Capabilities & Tools

| Agent | Framework | Tools/Skills | Input | Output |
|-------|-----------|--------------|-------|--------|
| **Policy** | None | Policy Document Analysis | Question | Answer |
| **Research** | ADK | Google Search | Query | Web Results + Analysis |
| **Provider** | LangGraph | MCP Server (Doctor Lookup) | Criteria | Provider List |
| **Sequential** | ADK | ← Policy + Research | Query | Combined Answer |
| **Healthcare** | BeeAI | ← All Agents | Query | Routed Response |

---

## 🔄 Communication Patterns

### A2A (Agent-to-Agent) Protocol
Agents communicate via HTTP using the A2A protocol:
- Standardized request/response format
- Automatic routing through the framework
- Built-in error handling and retries

### MCP (Model Context Protocol)
Provider Agent uses MCP for tool integration:
- Stdio-based communication with MCP server
- Tool definitions and execution
- Provider data access via structured interface

### Framework Patterns
- **No Framework:** Raw Python + LLM (policy_agent.py)
- **A2A SDK Only:** Minimal framework, shows SDK patterns (a2a_policy_agent.py)
- **ADK:** Higher-level agent framework with tools (a2a_research_agent.py)
- **LangGraph:** Advanced orchestration with state management (a2a_provider_agent.py)
- **BeeAI:** Requirement-driven orchestration (a2a_healthcare_agent.py)

---

## 💡 Key Concepts

### Agent Composition
- **Vertical:** Single agent, multiple tools (e.g., Provider Agent with MCP)
- **Horizontal:** Multiple agents, orchestrated (e.g., Healthcare Concierge)
- **Sequential:** Agents in a pipeline (e.g., Sequential Agent)

### No-Framework Approach
[policy_agent.py](policy_agent.py) demonstrates pure LLM-based Q&A without frameworks to understand fundamental patterns.

### SDK-First Approach
[a2a_policy_agent.py](a2a_policy_agent.py) and [policy_client.py](policy_client.py) show A2A SDK usage in isolation, useful for learning the protocol.

### Tool Integration
- **Google Search:** Via ADK's built-in tools
- **MCP Server:** Via stdio communication from LangGraph agents

### Agentic Orchestration
BeeAI's Requirements framework enables intelligent routing without hardcoded logic.

---

## 📚 Extension Points

### Adding a New Agent
1. Create a new file: `a2a_<agent_name>.py`
2. Implement using preferred framework (ADK, LangGraph, BeeAI, or bare SDK)
3. Expose via A2A by running on a unique port
4. Register with orchestrator in [a2a_healthcare_agent.py](a2a_healthcare_agent.py)

### Adding New Tools
- **Google Search:** Already integrated in Research Agent
- **MCP Tools:** Add tool definitions to [mcp_server.py](mcp_server.py)
- **Custom Tools:** Implement in agent and register with framework

### Expanding Data
- **Provider Database:** Update [data/doctors.json](data/doctors.json)
- **Policy Documents:** Add PDFs and update policy agent logic

---

## 🧪 Testing & Diagnostics

```powershell
# Check LLM connectivity
uv run testing/check.py

# Test individual agents
uv run policy_client.py              # Test Policy Agent
uv run a2a_healthcare_client.py      # Test Healthcare Concierge

# Monitor logs
# Check terminal output of each agent for detailed execution logs
```

---

## 📖 Documentation Map

- **[a2a_healthcare_agent.py](a2a_healthcare_agent.py)** - Orchestrator logic and agent coordination
- **[a2a_policy_agent.py](a2a_policy_agent.py)** - A2A Server implementation (SDK reference)
- **[policy_agent.py](policy_agent.py)** - Pure Python Q&A (no framework reference)
- **[adk_sequential_agent.py](adk_sequential_agent.py)** - ADK sequential composition
- **[a2a_research_agent.py](a2a_research_agent.py)** - ADK with tools integration
- **[a2a_provider_agent.py](a2a_provider_agent.py)** - LangGraph with MCP integration
- **[mcp_server.py](mcp_server.py)** - MCP server implementation
- **[helpers.py](helpers.py)** - Shared utilities and helpers
- **[policy_client.py](policy_client.py)** - A2A Client reference implementation

---

## 🚀 Learning Path

1. **Start here:** [policy_agent.py](policy_agent.py) - Understand basic Q&A
2. **SDK foundations:** [a2a_policy_agent.py](a2a_policy_agent.py) + [policy_client.py](policy_client.py) - Learn A2A protocol
3. **Tool integration:** [a2a_research_agent.py](a2a_research_agent.py) - See ADK with tools
4. **Advanced patterns:** [a2a_provider_agent.py](a2a_provider_agent.py) - Learn MCP integration
5. **Orchestration:** [a2a_healthcare_agent.py](a2a_healthcare_agent.py) - Understand agent coordination
6. **Full example:** Run all agents together and explore client interactions

---

## 📝 Notes

- Each agent runs on its own port to avoid conflicts
- The healthcare concierge automatically discovers agents at configured ports
- All agents use async/await for efficient I/O
- Environment variables must be set before starting agents
- MCP server starts automatically when the provider agent runs

---

## ⚖️ License

(Include license information if applicable.)

---

_Last updated: March 4, 2026_
