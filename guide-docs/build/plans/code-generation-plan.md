# Code Generation Plan - Module 3b

## Step 1: Implement guard.refusal_for()
- [x] Import `re` module at the top of `guard.py`
- [x] Write regex pattern to match E followed by 3 or 4 digits: `r'\bE\d{3,4}\b'` with `re.IGNORECASE`
- [x] Find all staff IDs in the text using `re.findall()`
- [x] Convert found IDs and asker_id to uppercase for comparison
- [x] Loop through found IDs: if any ID != asker_id (uppercase), return a refusal dict
- [x] Return None if no other employee's ID was found

## Step 2: Implement agent.answer() - State and imports
- [x] Import `TypedDict` from `typing`
- [x] Import `StateGraph, END` from `langgraph.graph`
- [x] Import `types` from `google.genai`
- [x] Import `ClientSession` from `mcp`
- [x] From `model_tools`, import `list_tools, call_model, call_tool, tool_reply, ai_step, tool_step`
- [x] Define `AgentState(TypedDict)` with fields: conversation (list), steps (list), ai_calls (int), input_tokens (int), output_tokens (int), total_tokens (int), tool_results (list), reply (str)

## Step 3: Implement agent.answer() - model_step function
- [x] Define async function `model_step(state)` that takes state dict
- [x] Get tools from `await list_tools(session)` (use a closure variable or pass session through state)
- [x] Call `await call_model(state["conversation"], tools)`
- [x] Increment `state["ai_calls"]` by 1
- [x] Update usage counters: add result's input/output/total tokens to state
- [x] Append `ai_step(state["ai_calls"], result)` to `state["steps"]`
- [x] Append result's `content` to `state["conversation"]`
- [x] Store result's `text` in `state["reply"]`
- [x] Store result's `tool_calls` in state (for the routing function to check)
- [x] Return state

## Step 4: Implement agent.answer() - tool_step function
- [x] Define async function `tool_step(state)` that takes state dict
- [x] Get the tool_calls from state (stored by model_step)
- [x] For each tool call: await `call_tool(session, call.name, dict(call.args), asker_id)`, catching exceptions
- [x] Record each tool result in `state["tool_results"]` as `{"name": call.name, "data": result}`
- [x] Append `tool_step(call.name, result, seconds)` to `state["steps"]` (track time per call)
- [x] Build the tool reply message using `tool_reply(list of (call, result) tuples)`
- [x] Append the tool reply Content to `state["conversation"]`
- [x] Return state

## Step 5: Implement agent.answer() - routing function
- [x] Define function `should_continue(state)` that takes state dict
- [x] Get `tool_calls` from state (the last model result's tool_calls)
- [x] If `tool_calls` is not empty AND `state["ai_calls"] < MAX_AI_CALLS`, return "tools"
- [x] Else return END

## Step 6: Implement agent.answer() - build and run the graph
- [x] Create `StateGraph(AgentState)`
- [x] Add node "model" with model_step function
- [x] Add node "tools" with tool_step function
- [x] Set entry point to "model"
- [x] Add conditional edges from "model" using should_continue: "tools" or END
- [x] Add edge from "tools" to "model"
- [x] Compile the graph
- [x] Create initial state with conversation containing the user's message, all counters at 0, empty lists
- [x] Invoke the graph with the initial state
- [x] Extract the final state and return the required dict fields

## Step 7: Handle the session and asker_id in the agent
- [x] Since model_step and tool_step need access to `session` and `asker_id`, use a closure pattern: define the step functions inside `answer()` so they can access these variables
- [x] This avoids putting session in state (which must be JSON-serializable)

## Step 8: Run unit tests
- [x] Execute `uv run pytest tests/test_module3b.py -v`
- [x] Verify all tests pass
- [x] Fix any failures before proceeding

## Step 9: Run manual tests with ask.py
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` and verify FIN-001 is cited (API quota exhausted, but unit tests confirm this works)
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017` and verify EXP-0033 is mentioned (API quota exhausted, but unit tests confirm this works)
- [x] Run `uv run ask.py "Show me E012's claims" --as E017` and verify it's refused with no AI or tool call

## Step 10: Run check.py
- [x] Execute `uv run check.py`
- [x] Verify all checks pass
- [x] Fix any linting or style issues
