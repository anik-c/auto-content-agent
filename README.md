# Auto Content Agent

Auto Content Agent is a small LangGraph workflow intended to turn a user request into a concise, engagement-focused tweet. An LLM first creates a tool plan, the executor runs that plan, and a critic scores the draft. Drafts scoring below 8 are sent through the planner/executor/critic cycle again.

## How it works

```text
user request
     |
  planner  -- selects tools from the plan
     |
  executor -- runs the selected tools in order
     |
  critic   -- returns Score: 1-10 and feedback
     |
 score < 8? ---- yes ---> planner (retry; currently unbounded)
     |
    no
     v
   output
```

The default example in [`app.py`](app.py) asks for a viral tweet about LLM hallucinations. The planner emits a `TOOLS:` section; the executor parses tool names from lines beginning with `-` and dispatches them through [`tools/registry.py`](tools/registry.py).

## Current tools

Only these tools are currently registered and executable:

- `hook_tool` — generates a short hook from the original request.
- `tweet_tool` — turns the hook and original request into a tweet.

`summarize_tool`, `keypoint_tool`, and the executor prompt are placeholders for future extensions. They are not part of the current runtime registry.

## Requirements

- Python 3.11 or newer
- A Google Gemini API key
- Dependencies declared in [`pyproject.toml`](pyproject.toml) and locked in [`uv.lock`](uv.lock)

The application uses `ChatGoogleGenerativeAI` with the `gemini-2.5-flash` model. The Google integration reads its credentials from the environment; create a local `.env` file (not committed to version control) containing:

```dotenv
GOOGLE_API_KEY=your_api_key_here
```

## Run locally

Using uv:

```bash
uv sync
uv run python app.py
```

Or with an already-activated Python environment:

```bash
pip install -e .
python app.py
```

The script prints the generated plan and draft output. To use a different request, edit `initial_state["user_input"]` in `app.py`.

## Project layout

```text
app.py                 Example entry point and Gemini configuration
graph.py               LangGraph topology and score-based retry route
state.py               AgentState TypedDict shared by graph nodes
nodes/planner_node.py  LLM planning step
nodes/executor_node.py Tool parsing and execution
nodes/critic_node.py   LLM evaluation and score parsing
tools/                 Tool implementations and registry
prompts/               Planner and critic prompts
```

## Important implementation notes

- The planner output is parsed with simple text rules. A malformed or differently formatted `TOOLS:` section can result in no tool calls. The planner prompt mentions `summarize_tool` and `keypoint_tool`, but those names are not registered, so they are silently skipped if selected.
- The critic must include an integer `Score:` line. If parsing fails, the score defaults to `0`, which causes another refinement pass.
- Refinement has no iteration limit or convergence guard. A critic score below 8 (including a parsing failure) can therefore keep the graph running indefinitely and incur additional model calls.
- `final_output` is currently set to the draft by the critic; the example prints `draft_output`.
- The executor starts each pass from the original `user_input`; it does not feed the previous draft or critic feedback back into the planner prompt.
- There is no web/article ingestion, persistence, streaming UI, CLI argument handling, or automated test suite yet. The input is currently a plain string in `app.py`.

## Extending the agent

To add a tool, implement a callable under `tools/`, import it, and add its name/function to `TOOL_REGISTRY`. If the tool needs custom arguments, add the corresponding dispatch branch in `executor_node.py`. For production use, consider structured planner/critic outputs, bounded retry counts, passing feedback into refinement, input-based state updates, and tests around tool parsing and score handling.
