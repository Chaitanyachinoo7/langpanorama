import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langserve import add_routes
from graph import app_graph

# Load environment variables
load_dotenv()

# Initialize FastAPI App
app = FastAPI(
    title="Lang Ecosystem API",
    description="A FastAPI backend exposing our LangGraph workflow.",
    version="1.0.0"
)

# Define Pydantic Models for Data Validation
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    """Simple endpoint to check if the server is running."""
    return {"status": "healthy"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    """
    Takes a user message, passes it through the LangGraph workflow,
    and returns the AI's response.
    """
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not configured in the .env file.")
    
    # Initialize the LangGraph state
    inputs = {"messages": [HumanMessage(content=request.message)]}
    
    try:
        # Invoke the graph synchronously
        # For production with long responses, consider app_graph.stream() with FastAPI's StreamingResponse
        result = app_graph.invoke(inputs)
        
        # Extract the final AI message from the state
        final_message = result["messages"][-1].content
        return ChatResponse(response=final_message)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error executing LangGraph: {str(e)}")

# =================================================================
# 🌟 The LangServe Magic 🌟
# Here we add LangServe to our FastAPI app.
# It automatically inspects our `app_graph`, generates the correct 
# Pydantic schemas for the input/output, and creates robust endpoints
# for /invoke, /batch, /stream, and /stream_events.
# =================================================================
add_routes(
    app,
    app_graph,
    path="/agent",
)

# If you want to run this file directly without uvicorn CLI
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
