from langgraph.graph import StateGraph, START,END
from state import AgentState
from nodes.planner_node import planner_node
from nodes.executor_node import executor_node
from nodes.critic_node import critic_node


def should_refine(state: AgentState):
    if state["score"] < 8:
        return "refine"
    return "end"


def build_graph(llm):
    builder = StateGraph(AgentState)

    builder.add_node("planner", lambda state: planner_node(state, llm))
    builder.add_node("executor", lambda state: executor_node(state, llm))
    builder.add_node("critic", lambda state: critic_node(state, llm))

    
    builder.add_edge(START,"planner")
    builder.add_edge("planner", "executor")
    builder.add_edge("executor", "critic")

    builder.add_conditional_edges(
        "critic",
        should_refine,
        {
            "refine": "planner",
            "end": END
        }
    )

    return builder.compile()