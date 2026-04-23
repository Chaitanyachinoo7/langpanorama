import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from graph import app_graph

# Load environment variables for LangSmith and OpenAI
load_dotenv()

def main():
    print("=========================================")
    print("🌟 Lang Ecosystem Demonstration App 🌟")
    print("=========================================")
    print("Components active:")
    print(" - 🦜🔗 LangChain: Abstractions & Models (ChatOpenAI)")
    print(" - 🦜🕸️ LangGraph: Stateful Workflow Management")
    print(" - 🦜🛠️ LangSmith: Observability & Tracing (via env vars)")
    print("=========================================\n")
    
    # Simple validation checks
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
        print("⚠️ WARNING: OPENAI_API_KEY is not set correctly in .env")
        print("The agent will fail when attempting to call the OpenAI model.\n")
        
    if not os.getenv("LANGCHAIN_API_KEY") or os.getenv("LANGCHAIN_API_KEY") == "your_langsmith_api_key_here":
        print("⚠️ WARNING: LANGCHAIN_API_KEY is not set correctly in .env")
        print("LangSmith tracing will not be published to your dashboard.\n")

    # Get user input
    print("Enter a prompt for the agent to demonstrate the workflow.")
    user_input = input("Prompt (or press Enter for default): ")
    if not user_input.strip():
        user_input = "Explain the relationship between LangChain, LangGraph, and LangSmith in 3 short sentences."

    # Initialize the state with the user's message
    inputs = {"messages": [HumanMessage(content=user_input)]}
    
    print("\n🚀 Invoking LangGraph Agent...\n")
    
    # Stream the graph execution
    try:
        for output in app_graph.stream(inputs):
            for key, value in output.items():
                print(f"--- Output from node '{key}' ---")
                print(value["messages"][-1].content)
                print("--------------------------------")
                
        print("\n✅ Execution complete.")
        print("If LangSmith is configured correctly, you can now check your LangSmith dashboard to see the full trace of this execution!")
    except Exception as e:
        print(f"\n❌ Error during execution: {e}")
        print("Please ensure your API keys are configured correctly in the .env file.")
        
    print("\n💡 To explore the visual side of the ecosystem (Langflow), run: ./start_langflow.sh")

if __name__ == "__main__":
    main()
