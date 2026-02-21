from langchain_core.messages import HumanMessage

def hook_tool(user_input: str, llm):
    prompt = f"""
Generate a highly engaging Twitter hook about:

{user_input}

Keep it short and attention-grabbing.
"""
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content