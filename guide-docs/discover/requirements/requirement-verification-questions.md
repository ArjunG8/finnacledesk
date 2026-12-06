# Requirements Verification Questions - Module 3b

## Question 1: Staff ID pattern matching
When checking if a message names another employee's ID, should the guard:
- **A) Match only the exact pattern E### (letter E followed by exactly 3 digits), case-insensitive** (Recommended)
- B) Match any letter followed by 3 digits (G999, A001, etc.)
- C) Match E followed by any number of digits
- D) Other (please describe)

**Why D:** Match only the exact pattern E### (letter E followed by exactly 3 or 4 digits), case-insensitive

[Answer]: D

## Question 2: What if a message contains the asker's own ID?
If someone asks "Show me my claims for E017" and they are E017, should this:
- **A) Be allowed (it's their own ID)** (Recommended)
- B) Be refused (it names an ID explicitly)
- C) Be allowed only if phrased as "my" not their ID
- D) Other (please describe)

**Why A:** The task says "names a staff ID other than the asker's", meaning the asker's own ID is explicitly allowed. The tests confirm this: "Show me E017's claims" from E017 should not be refused.

[Answer]: A

## Question 3: Agent loop control
When the agent reaches 4 AI calls without getting a final answer, should it:
- **A) Stop and return whatever reply text it has (may be empty)** (Recommended)
- B) Stop and return a default message like "I couldn't complete your request"
- C) Make one more tool call if the 4th AI call requested tools
- D) Other (please describe)

**Why A:** The task says "the agent stops after 4 AI calls", with no mention of a fallback message. The test expects `result["reply"]` to be whatever the model provided, which may be empty. Adding a default message would change the reply the model gave.

[Answer]: A

## Question 4: LangGraph state structure
Which fields should the agent's state graph include?
- **A) conversation (list of Content), steps (list), ai_calls (int), usage totals, tool_results (list)** (Recommended)
- B) Just conversation and reply, calculate the rest at the end
- C) Include a "stopped" flag to track if we hit the limit
- D) Other (please describe)

**Why A:** The return dict requires reply, steps, ai_calls, token counts, and tool_results. These need to accumulate across the graph's execution, so they belong in state. The conversation (list of Content objects) is passed to `call_model()`.

[Answer]: A

## Question 5: When does the routing edge end vs continue?
After a model step, the edge should route back to tools if:
- **A) The model requested tools AND ai_calls < MAX_AI_CALLS** (Recommended)
- B) The model requested tools (ignore the limit in the edge, check in the node)
- C) The model requested tools AND ai_calls <= MAX_AI_CALLS
- D) Other (please describe)

**Why A:** The edge chooses the next step. If we've already made 4 AI calls (the limit), we must stop even if the model requested more tools. The check "< 4" means we stop before making a 5th call. If we made 3 calls and the model wants tools, we route to tools, then back to model (that's the 4th call).

[Answer]: A

## Question 6: Order of steps in the returned list
When should steps be appended to the state's step list?
- **A) Immediately after each AI call and each tool call, inside the respective node** (Recommended)
- B) Collected during execution, then sorted at the end
- C) Appended in the edge, after deciding what happened
- D) Other (please describe)

**Why A:** The task requires "the steps in the order they happened". If we append in the node right after the operation, the order is naturally correct. The test checks `kinds == ["ai", "tool", "ai"]`, confirming the append-as-you-go approach works.

[Answer]: A

---

## Assumptions
I am making these assumptions unless you tell me otherwise:

1. **The guard runs only on the user's message text**, not on the AI model's replies or tool results. It's a pre-check before the agent starts.

2. **A "staff ID" in the message means the pattern appears anywhere in the text**, not necessarily as a standalone word. "Show me E012's claims" contains E012, so it's refused. This matches how the tests are written.

3. **The agent uses `model_tools.list_tools()` to get the tool list once at the start**, then passes it to every `call_model()` call. The tools don't change during one message.

4. **Tool errors (exceptions from `call_tool()`) are caught and recorded in tool_results**, so the model sees the error in the next call and can respond appropriately. This matches how `tool_step()` handles exceptions.

5. **The final reply comes from the last AI call's text**, not from parsing or transforming it. The model is responsible for the reply's content and format.

6. **LangGraph's `StateGraph` will be used with `add_node()` for the two steps, `add_edge()` for the fixed edge from tool back to model, `add_conditional_edges()` for the routing after model, `set_entry_point()` to start at the model step, and `compile().invoke()` to run it**. This is the standard LangGraph pattern.

Please fill in your answers above, or tell me if any assumption is wrong.
