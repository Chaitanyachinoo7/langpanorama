import operator
from typing import Annotated, TypedDict

from langchain_core.messages import AnyMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END

# 1. Define the State
# The state is a dictionary that tracks the conversation history.
class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]

# 2. Define the Nodes
def call_model(state: AgentState):
    messages = state['messages']
    
    # Using LangChain's ChatOpenAI abstraction.
    # Because we'll set LANGCHAIN_TRACING_V2=true in the main script,
    # this call is automatically traced and sent to LangSmith.
    model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    response = model.invoke(messages)
    return {"messages": [response]}

# 3. Define the Graph (LangGraph)
workflow = StateGraph(AgentState)

# Add the model node
workflow.add_node("agent", call_model)

# Set entry point
workflow.set_entry_point("agent")

# Add edge to END (simplest possible graph: start -> agent -> end)
workflow.add_edge("agent", END)

# Compile the graph
app_graph = workflow.compile()
