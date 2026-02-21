from graph import build_graph
from state import AgentState
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

graph = build_graph(llm)

initial_state: AgentState = {
    "user_input": "Create a viral tweet about LLM hallucination",
    "plan": "",
    "intermediate_steps": [],
    "draft_output": "",
    "critic_feedback": "",
    "final_output": ""
}

result = graph.invoke(initial_state)

print("----- PLAN -----")
print(result["plan"])

print("\n----- DRAFT OUTPUT -----")
print(result["draft_output"])