from langgraph.graph import StateGraph, END
from src.graph.state import AgentState
from src.agents.reviewer import ReviewerAgent
from src.agents.writer import DocWriterAgent
from src.agents.manager import ManagerAgent
from langgraph.checkpoint.memory import MemorySaver

def create_graph(api_key: str):
    # Initialize Agents with explicit key
    reviewer = ReviewerAgent(api_key=api_key)
    writer = DocWriterAgent(api_key=api_key)
    manager = ManagerAgent(api_key=api_key)

    # Create Graph
    workflow = StateGraph(AgentState)

    # Add Nodes
    workflow.add_node("reviewer", reviewer.invoke)
    workflow.add_node("writer", writer.invoke)
    workflow.add_node("manager", manager.invoke)

    # Add Edges
    workflow.set_entry_point("reviewer")
    workflow.add_edge("reviewer", "writer")
    workflow.add_edge("writer", "manager")
    workflow.add_edge("manager", END)

    # Compile with persistence
    memory = MemorySaver()
    app = workflow.compile(checkpointer=memory)
    
    return app
