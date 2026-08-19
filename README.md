# Multi-Agent Research Assistant & FastMCP Server

A production-ready, scalable, robust multi-agent research assistant built with **LangGraph** (`create_react_agent`) and **FastMCP**.

---

##  System Architecture & Overview

```
                          +-------------------------+
                          |     Supervisor Agent    |
                          |  (LangGraph Supervisor) |
                          +------------+------------+
                                       |
                +----------------------+----------------------+
                |                                             |
                v                                             v
     +--------------------+                        +--------------------+
     |   Research Agent   |                        |   Analysis Agent   |
     |   (Worker Tool)    |                        |   (Worker Tool)    |
     +---------+----------+                        +---------+----------+
               |                                             |
               v                                             v
  +--------------------------+                  +--------------------------+
  |  search_knowledge_base   |                  |  compare_texts           |
  |  (RAG / JSON Store)      |                  |  summarize_text          |
  +--------------------------+                  +--------------------------+
```

---

##  Key Capabilities & Assignment Requirements

1. **Research Worker Agent**:
   - Built using LangGraph `create_react_agent`.
   - Equipped with `search_knowledge_base` RAG tool querying structured local knowledge base (`data/knowledge_base.json`).
   - Domain-specific system prompt focused on accurate factual retrieval.

2. **Analysis Worker Agent**:
   - Built using LangGraph `create_react_agent`.
   - Equipped with `compare_texts` and `summarize_text` tools.
   - Domain-specific system prompt focused on structured trade-off evaluations and text synthesis.

3. **Supervisor Agent**:
   - Wraps Research Agent (`research_worker_tool`) and Analysis Agent (`analysis_worker_tool`) as invokable `@tool` functions.
   - Features system prompt routing instructions to intelligently delegate single-worker or multi-worker collaborative queries.

4. **FastMCP Server & Client**:
   - FastMCP Server (`src/mcp_server.py`) exposing 3 tools:
     - `get_weather(city: str)`
     - `get_news(topic: str)`
     - `get_knowledge_entry(topic: str)`
   - FastMCP Client (`src/mcp_client.py`) demonstrating standard Stdio transport connection, tool discovery, and remote tool execution.

---

##  Project Directory Structure

```
multi-agent-research-assistant-and-mcp-server/
├── .env.example              # Template environment variable configuration
├── requirements.txt          # Production python dependencies
├── README.md                 # Technical documentation & usage guide
├── test_system.py            # Comprehensive verification test script
├── main.py                   # Main entry point running full test scenarios
├── data/
│   └── knowledge_base.json   # Structured knowledge base document store
└── src/
    ├── __init__.py
    ├── config.py             # Config factory (Ollama, OpenAI, Gemini, Groq, Anthropic)
    ├── mcp_server.py         # FastMCP Server exposing tools over Stdio
    ├── mcp_client.py         # FastMCP Client demonstrating tool invocation
    ├── tools/
    │   ├── __init__.py
    │   ├── research_tools.py # search_knowledge_base tool
    │   └── analysis_tools.py # compare_texts & summarize_text tools
    └── agents/
        ├── __init__.py
        ├── research_agent.py # Research Agent (create_react_agent)
        ├── analysis_agent.py # Analysis Agent (create_react_agent)
        └── supervisor.py     # Supervisor Agent & worker tool wrappers
```

---

## 🛠️ Quickstart & Setup Guide

### 1. Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

Copy `.env.example` to `.env` and set your preferred model provider:

```bash
cp .env.example .env
```

Default configuration uses **local Ollama** (`qwen3:0.6b` or `qwen3:1.7b`):
- To use local Ollama: ensure Ollama is running (`ollama serve`).
- To use Cloud LLMs: set `LLM_PROVIDER=openai` (or `gemini`, `groq`) and add your API key in `.env`.

---

##  Running the System

### 1. Run Main Multi-Agent & MCP Test Suite

```bash
python main.py
```

### 2. Run Comprehensive Verification Script

```bash
python test_system.py
```

### 3. Run FastMCP Client & Server Demonstration Standalone

```bash
python src/mcp_client.py
```

---

## 🧪 Verification & Output Summary

- **Single-Worker Research Routing**: Supervisor delegates factual queries (e.g. *"What is MCP?"*) to `research_worker_tool`.
- **Single-Worker Analysis Routing**: Supervisor delegates comparative queries (e.g. *"Compare Monolith and Microservices"*) to `analysis_worker_tool`.
- **Multi-Worker Collaboration**: Supervisor coordinates sequential execution (Research worker gathers context -> Analysis worker synthesizes comparison).
- **FastMCP Tool Calls**: Client discovers exposed tools and invokes `get_weather`, `get_news`, and `get_knowledge_entry` returning structured JSON / Text contents.
