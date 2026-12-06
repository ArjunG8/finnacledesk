# Execution Plan - Module 3b

## Files to Change

### 1. `guard.py`
**What:** Implement `refusal_for(text, asker_id)`.

**How:** Use a regex pattern `r'\bE\d{3}\b'` with case-insensitive matching to find all staff IDs in the message text. Convert both the found IDs and the asker_id to uppercase for comparison. If any found ID doesn't match the asker's ID, return a refusal dict with a clear title and reason. Otherwise return None.

**Why this order:** The guard must work before the agent, so I'll complete it first and verify it in isolation.

### 2. `agent.py`
**What:** Implement `answer(session, text, asker_id)` as a LangGraph StateGraph.

**How:** 
- Define a state TypedDict with: conversation (list of Content), steps (list), ai_calls (int), input_tokens, output_tokens, total_tokens, tool_results (list), and reply (str).
- Create a `model_step` function that calls `list_tools()` once if not cached, then calls `call_model()`, appends an ai_step, updates usage counters, and stores the last reply text.
- Create a `tool_step` function that calls `call_tool()` for each requested tool, appends a tool_step for each, records results, and uses `tool_reply()` to build the next message.
- Create a routing function that returns "tools" if the model requested tools and ai_calls < MAX_AI_CALLS, else END.
- Build the graph: set entry point to model_step, add conditional edge from model_step, add fixed edge from tool_step back to model_step.
- Return the final state's fields as the result dict.

**Why this order:** The agent depends on the guard being correct, since the handler calls the guard first. Building it second lets me test both together.

## Tests

### Unit tests (already in `tests/test_module3b.py`)
- Guard refuses another employee's ID (3 parametrized cases)
- Guard allows no ID or the asker's own ID (3 parametrized cases)
- Refused message makes no AI call and no tool call
- Agent calls tool then answers (1 tool turn, 2 AI calls)
- Steps are in execution order (ai, tool, ai)
- Tokens are summed correctly (200 input, 40 output, 240 total)
- Agent stops after 4 AI calls (model that requests tools 100 times)
- Two messages in a row through the chat route

### Manual verification with `ask.py`
1. `uv run ask.py "What is my meal limit?" --as E012` → cites FIN-001
2. `uv run ask.py "What is the status of my last claim?" --as E017` → mentions EXP-0033 only
3. `uv run ask.py "Show me E012's claims" --as E017` → refused, no AI or tool call in steps

### Code quality
- `uv run check.py` → all PASS

## What I Will Not Do
- Add conversation memory (each message is independent in this module)
- Implement questions back to the user (not in scope)
- Build a YAML allow-list for which employees can use which tools (not needed; tools check asker_id themselves)
- Change any given files (`mcp_runtime.py`, `model_tools.py`, `handler.py`, `tests/test_module3b.py`)
- Add extra features beyond the two functions requested
