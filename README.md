# Multi-Agent Coordination Protocol (MCP) Prototype

## The Real Problem
The agentic AI community struggles with a lack of robust multi-agent coordination and communication. Developers find it difficult to enable agents to dynamically interact, share context, and collectively achieve goals. This includes challenges in integrating different agent runtimes, ensuring compatibility across various LLM providers, and establishing standardized protocols for agent-to-agent communication. The current landscape often leads to ad-hoc, brittle solutions for multi-agent systems.

## Why This Project Shape/Stack Was Chosen
A simple Python package was chosen because it provides a quick, accessible way to define and demonstrate a basic multi-agent coordination protocol. Python is widely used in the AI community, making the prototype easy to understand and extend. The core idea is to define a message passing interface and a simple "broker" concept, which can be implemented with minimal dependencies. This prototype focuses on the communication aspect, which can be layered on top of any agent runtime or LLM provider. The "protocol" is demonstrated through a simple message bus pattern.

## Setup and Usage Instructions

1.  **Install Poetry (if you don't have it):**
    ```bash
    pip install poetry
    ```

2.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

3.  **Install dependencies:**
    ```bash
    poetry install
    ```

4.  **Run the prototype:**
    ```bash
    poetry run python mcp_prototype/main.py
    ```

## GEMINI_API_KEY Requirement
GEMINI_API_KEY is **NOT** required to run this prototype. It focuses purely on the communication and coordination mechanics, not on the LLM's generative capabilities.
