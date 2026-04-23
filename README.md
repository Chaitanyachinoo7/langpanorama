# Lang Ecosystem Demonstration Application

This project demonstrates a complete integration of the modern AI engineering ecosystem provided by LangChain and its sister projects. 

It provides a concrete example of how **LangChain**, **LangGraph**, **LangSmith**, and **Langflow** work together to build, orchestrate, monitor, and visually design LLM applications.

## 🌟 The Ecosystem Components

1. **LangChain (`graph.py`, `main.py`)**: Provides the core abstraction layers. In this project, it is used to instantiate the LLM (`ChatOpenAI`) and handle message structures (`HumanMessage`, `AnyMessage`).
2. **LangGraph (`graph.py`)**: Provides the orchestration layer. It manages the state (`AgentState`) and execution graph (`StateGraph`) to allow for cyclic, multi-actor workflows.
3. **LangSmith (`.env`, `main.py`)**: Provides the observability and tracing layer. By simply configuring environment variables, every LLM call, prompt, and execution step is logged to the LangSmith dashboard for debugging and evaluation.
4. **Langflow (`start_langflow.sh`)**: Provides the visual prototyping layer. It offers a drag-and-drop UI to design and experiment with LangChain and LangGraph flows without writing code.

---

## 🛠️ Setup Instructions

### 1. Install Dependencies
This project uses [uv](https://github.com/astral-sh/uv), an extremely fast Python package and environment manager written in Rust.

First, install `uv` if you haven't already:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Create a virtual environment and install the dependencies (it will use `pyproject.toml` or `requirements.txt`):
```bash
# Create a virtual environment
uv venv

# Activate the virtual environment (Linux/WSL)
source .venv/bin/activate

# Install all dependencies lightning fast
uv pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy the provided `.env.example` file to create your local `.env` file:

```bash
cp .env.example .env
```

Open the `.env` file and fill in your API keys:
*   `OPENAI_API_KEY`: Required to use the OpenAI models.
*   `LANGCHAIN_API_KEY`: Required to trace runs in LangSmith. You can get this by signing up at [smith.langchain.com](https://smith.langchain.com).

---

## 🚀 Running the Application

### 1. Run the LangGraph Orchestrator (CLI)
This will start the Python application. It takes your input, passes it through the LangGraph workflow, uses LangChain to interact with the LLM, and automatically traces the execution to LangSmith.

```bash
python main.py
```
*After running, log in to your LangSmith dashboard to see the detailed trace of the agent's execution!*

### 2. Launch Langflow (Visual IDE)
If you want to visually design or test flows, start the Langflow server:

```bash
./start_langflow.sh
```
This will launch a local web server (typically at `http://127.0.0.1:7860`). Open that URL in your browser to start building with the visual canvas.
