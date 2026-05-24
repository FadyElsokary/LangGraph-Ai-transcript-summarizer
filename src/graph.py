from langgraph.graph import StateGraph, END
from src.state import MeetingState
from src.nodes import agent_node, summarize_node, action_items_node, should_continue

def create_graph():
    # Step 1: # Create graph with our state 
    graph = StateGraph(MeetingState)
    
    # Step 2: Add Nodes
    graph.add_node("agent_node", agent_node)
    graph.add_node("summarize_node", summarize_node)
    graph.add_node("action_items_node", action_items_node)
    
    # Step 3: Entry Point
    graph.set_entry_point("agent_node")
    
    # Step 4: Regular Edges
    #summarize_node → go back to agent_node
    graph.add_edge("summarize_node", "agent_node")
    # after action_items_node → go back to agent_node
    graph.add_edge("action_items_node", "agent_node")
    
    
    # Step 5: Conditional Edge
    #agent_node → call should_continue to decide
    graph.add_conditional_edges(
        "agent_node",
        should_continue,
        {
            "summarize_node"    : "summarize_node",
            "action_items_node" : "action_items_node",
            "END"               : END 
        }
    )
    
    # Step 6: Compile
    return graph.compile()

app = create_graph()
