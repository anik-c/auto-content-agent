# ReAct-based Twitter Content Agent

An agentic AI system that converts long-form articles into concise, high-impact Twitter posts using a **Planner + Tools (ReAct) architecture**.

This project focuses on **system design, data handling, and decision-making**, not just LLM integration.

---

## Problem

Naive LLM pipelines fail when:
- input articles are long, noisy, or inconsistent
- outputs hallucinate or exaggerate claims
- there is no traceability or debugging path

This project explores how **planner-driven agents** improve reliability and inspectability.

---

## Architecture

**Data → Planner → Tools → Output**

- Planner (LLM) decides *what to do*
- Tools execute *how to do it*
- Clear separation of responsibilities

### Tools
- `summarize_tool` – condenses raw articles
- `hook_tool` – generates attention-grabbing hooks
- `tweet_tool` – produces concise viral tweets

Each function is implemented as a **tool**, not a utility, to enable agent reasoning and extensibility.

---

## Tech Stack

- Python
- LangGraph
- LangChain
- Gemini / Mistral (pluggable)
- ReAct Pattern

