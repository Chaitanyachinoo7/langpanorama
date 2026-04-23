# 🚀 Lang Ecosystem Runbook

This runbook provides the definitive steps to start, manage, and troubleshoot the Lang Ecosystem application (FastAPI Backend + LangGraph + Langflow) in your local Linux/WSL environment.

---

## 🏗️ Phase 1: Initial Setup

### 1. Configure Secrets
Before doing anything, you must create your environment file.
```bash
# 1. Copy the example file
cp .env.example .env

# 2. Open .env in your editor (e.g., nano, vim, code)
nano .env
```
*   **Mandatory:** Replace `your_openai_api_key_here` with a valid OpenAI API key.
*   **Optional (but recommended):** Replace `your_langsmith_api_key_here` with a LangSmith key for tracing.

---

## 🏃 Phase 2: Running the Application

You have two ways to run this application: via **Docker** (Recommended) or **Locally** (via `uv`).

### Method A: Docker (Recommended)
This runs the FastAPI backend and Langflow side-by-side in isolated containers.

**1. Build and Start the Containers**
```bash
docker compose up --build -d
```
*(The `-d` flag runs them in the background so your terminal isn't blocked).*

**2. Verify they are running**
```bash
docker compose ps
```
You should see `lang_api` (Port 8000) and `lang_visual_ide` (Port 7860) as "Up".

**3. Access the Services**
*   **FastAPI Backend (Swagger UI):** Open `http://localhost:8000/docs` in your browser.
*   **Langflow UI:** Open `http://localhost:7860` in your browser.

**4. Stop the Containers**
```bash
docker compose down
```

### Method B: Local Development (Using `uv`)
If you want to develop and run scripts directly in your WSL terminal without Docker.

**1. Setup Environment**
```bash
# Install uv if you haven't
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment and activate it
uv venv
source .venv/bin/activate

# Install dependencies lightning fast
uv pip install -r requirements.txt
```

**2. Run the CLI Version (Basic testing)**
```bash
python main.py
```

**3. Run the FastAPI Server (Local Hot-Reload)**
```bash
uvicorn server:app --reload
```

---

## 🧪 Phase 3: Testing the API

If you are running the FastAPI server (either via Docker or Local), you can test the AI agent using `curl` from your terminal:

```bash
curl -X 'POST' \
  'http://localhost:8000/chat' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "message": "Explain LangChain in one sentence."
}'
```
You should receive a JSON response from the OpenAI model via LangGraph.

---

## 🛠️ Phase 4: Common Troubleshooting & FAQ

### Issue 1: "HTTP 500: OPENAI_API_KEY is not configured"
*   **Symptom:** The API or CLI crashes immediately when you send a message.
*   **Cause:** The application cannot find a valid OpenAI key in the `.env` file.
*   **Fix:** Ensure you have copied `.env.example` to `.env` and replaced the placeholder text. If using Docker, you must run `docker compose down` and `docker compose up -d` after editing the `.env` file to reload the variables.

### Issue 2: "uv: command not found"
*   **Symptom:** When trying to run `uv venv`, WSL says the command doesn't exist.
*   **Fix:** The installer adds `uv` to your `~/.cargo/bin` or `~/.local/bin`. You need to restart your terminal or source your profile (`source ~/.bashrc` or `source ~/.zshrc`).

### Issue 3: "Port 8000 or 7860 is already in use"
*   **Symptom:** Docker compose fails to start, complaining about port binding.
*   **Cause:** Another application (or a zombie Python process) is already using that port.
*   **Fix:** 
    1. Find the process ID (PID) using the port: `lsof -i :8000` (or 7860).
    2. Kill the process: `kill -9 <PID>`

### Issue 4: Docker changes aren't updating (Hot-reload failing)
*   **Symptom:** You edit `graph.py`, but the API doesn't change its behavior.
*   **Cause:** WSL volume mounting issues, or you are modifying the wrong file.
*   **Fix:** The `docker-compose.yml` is configured to mount your local directory (`.:/app`) and uses `uvicorn --reload`. Ensure your Docker Desktop WSL integration is enabled for your specific distro in Docker Desktop Settings -> Resources -> WSL Integration.

### Issue 5: LangSmith traces are not showing up
*   **Symptom:** The app works, but nothing appears in your LangSmith dashboard.
*   **Fix:** 
    1. Ensure `LANGCHAIN_TRACING_V2=true` is set in your `.env`.
    2. Ensure your `LANGCHAIN_API_KEY` is correct.
    3. Ensure `LANGCHAIN_PROJECT=lang-ecosystem-demo` matches the project name you expect to see in the LangSmith UI.

### Issue 6: Langflow UI is blank or hanging
*   **Symptom:** You open `http://localhost:7860` and the screen is white or loading forever.
*   **Cause:** Langflow is still downloading models/compiling assets in the background on its first run.
*   **Fix:** Check the logs: `docker compose logs -f langflow`. Wait until you see "Uvicorn running on http://0.0.0.0:7860". If it completely crashes, try increasing Docker's allocated memory (Langflow can be memory-heavy on startup).
