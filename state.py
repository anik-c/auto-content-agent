from typing import TypedDict, List


class AgentState(TypedDict):
    user_input: str
    plan: str
    intermediate_steps: List[str]
    draft_output: str
    critic_feedback: str
    score:int
    final_output: str