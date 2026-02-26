from langchain_core.tools import tool

@tool
def summarize_tool(text: str) -> str:
    """
    Summarizes the given article text.
    This tool is used by the Planner/Executor in the ReAct loop.
    """
    return text[:500] 