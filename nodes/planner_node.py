from prompts.planner_prompt import PLANNER_PROMPT
from langchain_core.messages import HumanMessage


def planner_node(state,llm):
    user_input = state["user_input"]

    response = llm.invoke([
        HumanMessage(content=PLANNER_PROMPT + f"\n\nUSER REQUEST:\n{user_input}")
    ])

    return {
        "plan": response.content
    }