from langchain_core.messages import HumanMessage
from prompts.critic_prompt import CRITIC_PROMPT


def critic_node(state, llm):
    draft = state["draft_output"]

    response = llm.invoke([
        HumanMessage(content=CRITIC_PROMPT + f"\n\nTweet:\n{draft}")
    ])

    content = response.content

    # Parse score
    score = 0
    if "Score:" in content:
        try:
            score_line = content.split("Score:")[1].split("\n")[0]
            score = int(score_line.strip())
        except:
            score = 0

    return {
        "critic_feedback": content,
        "score": score,
        "final_output": draft
    }