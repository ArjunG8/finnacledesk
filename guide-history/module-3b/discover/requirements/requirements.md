# Requirements - Module 3b: The Guard and The Agent

## Goal
Add a guardrail that blocks questions about other employees' data before any AI call, and implement an agentic loop where the AI model chooses which tools to call, the desk executes them, and the model answers from the results. This protects employee privacy in code (not just in a prompt) and limits cost by stopping after 4 AI calls.

## Functional Requirements

### FR1: Guard against unauthorized access
The guard checks the user's message text before the agent runs. If the message contains a staff ID (the pattern E### like E012 or e012, case-insensitive) that is not the asker's own ID, the guard returns a refusal. The refusal includes a title and a reason in plain language. If the message names no staff ID, or only the asker's own ID, the guard returns None and the message proceeds to the agent.

**Test:** Unit tests verify that "Show me E012's claims" from E017 is refused, while "Show me E017's claims" from E017 and "What is my meal limit?" from E012 are not refused. An integration test confirms a refused message returns a refusal step with no AI call and no tool call.

### FR2: Agentic loop with model and tool steps
The agent is a LangGraph StateGraph with two nodes: a model step that calls the AI, and a tool step that executes the tools the model requested. The state holds the conversation (a list of Gemini Content objects), the accumulated steps, the AI call count, usage totals, and tool results. After the model step, a conditional edge routes to the tool step if the model asked for tools and fewer than 4 AI calls have been made; otherwise it ends. After the tool step, an edge routes back to the model for the next turn.

**Test:** Unit tests verify the agent calls the tool then answers, that steps appear in the correct order (ai, tool, ai), and that tokens are summed across calls. The test with a model that never stops asking for tools confirms the agent stops at exactly 4 AI calls.

### FR3: Agent returns complete results
The agent returns a dict with the model's final reply text, the steps list in execution order, the number of AI calls, token counts (input, output, total), and the tool results. If the agent stops at the 4-call limit before the model gives a final answer, the reply is whatever text the model provided (which may be empty).

**Test:** The unit test checks all fields are present and correct. The integration test through the chat route verifies two messages in a row work, each with its own MCP connection.

## Guardrails

### G1: Privacy is enforced in code, not in a prompt
The guard runs before any AI call. A message naming another employee's ID never reaches the AI model, so the model cannot be talked out of the rule by a creative prompt. The pattern matching and ID comparison happen in Python code that cannot be bypassed.

**How enforced:** `guard.refusal_for()` is called in `handler.handle()` before `agent.answer()`. If it returns a refusal dict, the handler returns immediately with a refusal response and no AI call is made.

**Test:** The integration test "Show me E012's claims" from E017 confirms the response has a refusal step and `model.calls == 0`.

### G2: The agent stops after 4 AI calls to limit cost
A confused or adversarial model that keeps asking for tools in a loop is stopped after 4 calls. The limit is checked in the routing edge: if `ai_calls >= MAX_AI_CALLS`, the edge ends the graph even if the model requested more tools. This hard limit prevents runaway token usage.

**How enforced:** The state's `ai_calls` counter increments in the model step. The conditional edge checks `state["ai_calls"] < MAX_AI_CALLS` before routing to tools. MAX_AI_CALLS is a constant set to 4.

**Test:** The unit test with `tool_turns=100` (a model that never stops) confirms `model.calls <= 4` and `result["ai_calls"] <= 4`.

## What This Module Does Not Do
- Conversation memory across messages (each message is independent)
- Asking clarifying questions back to the user (the agent answers from tools only)
- An allow-list of which tools each employee may use (all employees can use all tools, as long as the tool's own logic checks the asker_id)

## Testing Strategy
1. Unit tests in `tests/test_module3b.py` cover the guard's pattern matching, the agent's loop behavior, step ordering, token accumulation, and the 4-call limit.
2. Integration test through the chat route (`POST /api/chat`) verifies two messages in a row, each with its own MCP session.
3. Manual tests with `ask.py` check real Gemini behavior: citing handbook rules, returning only the asker's claims, and refusing another employee's ID.
4. `check.py` lints the code for style and common errors.
