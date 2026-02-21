from tools.registry import TOOL_REGISTRY


def parse_tools(plan_text: str):
    tools_section = plan_text.split("TOOLS:")[-1]
    lines = tools_section.strip().split("\n")

    tool_list = []
    for line in lines:
        line = line.strip()
        if line.startswith("-"):
            tool_list.append(line.replace("-", "").strip())

    return tool_list


def executor_node(state, llm):
    user_input = state["user_input"]
    plan = state["plan"]

    tool_sequence = parse_tools(plan)

    intermediate_steps = []
    last_output = user_input  # initial input

    for tool_name in tool_sequence:

        tool_function = TOOL_REGISTRY.get(tool_name)

        if not tool_function:
            continue

        # Different tools may need different arguments
        if tool_name == "hook_tool":
            result = tool_function(user_input, llm)

        elif tool_name == "tweet_tool":
            result = tool_function(last_output, user_input, llm)

        else:
            result = tool_function(last_output, llm)

        last_output = result

        intermediate_steps.append({
            "tool": tool_name,
            "output": result
        })

    return {
        "intermediate_steps": intermediate_steps,
        "draft_output": last_output
    }