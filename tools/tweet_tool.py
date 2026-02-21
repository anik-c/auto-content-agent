from langchain_core.messages import HumanMessage

def tweet_tool(hook: str, user_input: str, llm):
    prompt = f"""
Using this hook:

{hook}

Create a viral tweet about:
{user_input}

Make it concise and engaging.
"""
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content