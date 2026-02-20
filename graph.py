from langgraph.graph import START,END,StateGraph
from state import AgentState
from nodes.planner_node import planner_node

def build_graph(llm):
    builder=StateGraph(AgentState)
    
    builder.add_node("planner", lambda state: planner_node(state, llm))
    
    builder.add_edge(START,"planner")
    builder.add_edge("planner",END)
    
    return builder.compile()