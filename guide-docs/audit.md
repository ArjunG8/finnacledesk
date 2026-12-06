# Module 3a: Audit Trail

This file records every stage, every student message, and every decision made during Module 3a.

---

## Start, 2026-12-06T10:51:59Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how AI agents use tools, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. Modules 1 and 2 already work: the desk answers Finance rule questions from the handbook and cites the rule ID.

In this module the desk gets its first tool for private data: an employee's own expense claims. A bank or a finance team cares about one thing above all here: an employee must never see someone else's claims, however the question is worded. That is why the tool must learn who is asking from the system, never from the AI model, which only writes the tool's arguments.

This is part 3a. Part 3b, later, builds the agent that decides when to call this tool. Until then the chat page can't use this tool, so check it with the commands in the success criteria, not in the chat page.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `finnacle_mcp_server/server.py`: an MCP server built with FastMCP. Its `search_handbook` tool is the pattern to follow: how a tool is declared, how its description is written, and how it reads who is asking.

- `mcp_runtime.py`: opens a fresh connection to the MCP server for each message and passes who is asking in the request's `_meta`. You don't need to change it.

- `tests/test_module3a.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

- `data/expense_claims.csv` and `data/employees.csv`: synthetic claims and staff.

</given>

<task>

Add one tool to `finnacle_mcp_server/server.py`: `get_my_expense_claims`. It returns the claims of the employee who is asking, newest first, as JSON.

</task>

<rules>

- Read the asker inside the tool with `getattr(ctx.request_context.meta, "asker_id", None)`. The meta is an object, not a dictionary. If there is no asker, raise an error that says so.

- Give the tool no inputs at all, so the model has no way to name an employee. Check that with a Pydantic model that accepts no fields.

- Write the tool's description for the AI model: what it returns, each field and its format (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input.

- Log to standard error only. The MCP server talks to the desk over standard output, so a single print breaks the connection.

- Use the library versions already pinned in `pyproject.toml`: `mcp` 1.30.0. If you think a version is wrong, check PyPI rather than your memory, because these versions are newer than most training data.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module3a.py` passes.

2. `uv run tools_check.py --as E017` lists EXP-0033 and no claim of any other employee.

3. `uv run tools_check.py --as E012` lists only E012's claims.

4. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the tool; suggest anything more at the end in one line instead of building it.

</how_we_work>
```
**Done:** Read the project structure, existing code patterns from `finnacle_mcp_server/server.py`, test requirements from `test_module3a.py`, and data files. Created `guide-docs/` folder structure for Module 3a.
**Decision:** Starting Module 3a workflow from the beginning.

---

## Requirements (Questions), 2026-12-06T10:57:58Z
**Student said:** "I have filled and saved"
**Done:** Asked 4 design questions in requirement-verification-questions.md about CSV parsing, error handling, date sorting, and amount formatting.
**Decision:** Student selected all recommended options (A for each question): use built-in csv module, raise error for missing files, sort by submitted_on date, return amounts as numbers.

---

## Requirements (Document), 2026-12-06T10:59:35Z
**Student said:** "approved"
**Done:** Wrote requirements.md with 8 functional requirements (FR1-FR8), 4 guardrails (G1-G4), and success criteria. Each requirement maps to a test case. All checklist items verified as PASS.
**Decision:** Requirements approved. Moving to execution plan next.

---

## Execution Plan, 2026-12-06T11:01:31Z
**Student said:** "approved"
**Done:** Wrote execution-plan.md describing changes to server.py only: empty Pydantic model, helper function to read CSV, and the tool function. Listed 4 tests to run and 6 items explicitly out of scope.
**Decision:** Execution plan approved. Moving to code generation plan next.

---

## Code Generation Plan, 2026-12-06T11:02:42Z
**Student said:** "approved"
**Done:** Wrote code-generation-plan.md with 7 checkboxed steps: 3 code steps (Pydantic model, helper function, tool function), 3 test steps (pytest, manual checks, system check), and 1 documentation step.
**Decision:** Code generation plan approved. Starting code implementation now.

---

## Code and Test Run, 2026-12-06T11:13:23Z
**Student said:** "approved"
**Done:** Implemented the tool in finnacle_mcp_server/server.py (60 lines: empty Pydantic model, CSV helper function, tool function with decorator and docstring). Ran all tests: pytest (7 passed), tools_check.py for E017 and E012 (correct filtering and sorting), check.py (8/8 passed). Wrote test-report.md with all output quotes.
**Decision:** Code and tests approved. Moving to Finish stage.

---

## Finish, 2026-12-06T11:13:39Z
**Module 3a complete.**

**What was delivered:**
- One MCP tool `get_my_expense_claims` in `finnacle_mcp_server/server.py`
- Takes zero parameters (empty Pydantic model enforces this)
- Reads employee identity from system context, never from AI model
- Returns only the requesting employee's claims as JSON, sorted newest first
- All 8 CSV fields included, with amount as integer and dates as YYYY-MM-DD
- Raises clear error if caller identity is missing
- Logs to stderr only (MCP protocol requirement)

**Tests passed:**
- All 7 pytest unit tests
- Manual verification for E017 (1 claim: EXP-0033)
- Manual verification for E012 (2 claims: EXP-0031, EXP-0027)
- Full system check (8/8 PASS)

**Privacy guarantee enforced:** Employee can only see their own claims. The tool accepts no input that the AI model controls; employee ID comes exclusively from the system runtime's request metadata.

**Next step:** Stage files and run key check, then commit when student provides commit message.
