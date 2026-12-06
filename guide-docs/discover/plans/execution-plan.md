# Module 3a: Execution Plan

## Overview

This module adds one MCP tool to the existing server. The work is contained to a single file with one new function and one helper function for reading claims data.

## Files to Change

### 1. `finnacle_mcp_server/server.py`
**Change type:** Add new code (tool declaration and helper function)

**What will be added:**
- An empty Pydantic model `GetMyExpenseClaimsInput` with no fields (input validation)
- A helper function `_read_claims_for(employee_id: str) -> list[dict]` that:
  - Reads `data/expense_claims.csv` using Python's built-in `csv.DictReader`
  - Filters rows where `employee_id` matches the parameter
  - Sorts by `submitted_on` date descending (newest first)
  - Converts amount from string to int
  - Returns the list of claim dictionaries
- The tool function `get_my_expense_claims(ctx: Context) -> str` decorated with `@mcp.tool()` that:
  - Reads `asker_id` from `ctx.request_context.meta` using `getattr()`
  - Raises `ValueError` if `asker_id` is `None`
  - Calls `_read_claims_for(asker_id)`
  - Returns the claims as a JSON string using `json.dumps()`
  - Logs the call to stderr using `logger.info()`

**Why these changes:**
- The empty Pydantic model enforces that the tool takes no input, satisfying FR2 and G1
- The helper function separates data reading logic from the tool declaration, making testing easier
- Reading the CSV on each call keeps the implementation simple and stateless
- Using `getattr()` with the meta object follows the pattern established by `asker_id_from()` already in the file

**Where in the file:** After the `search_handbook` tool, in the section marked for Module 3a additions

## Tests to Run

### 1. Unit tests: `uv run pytest tests/test_module3a.py`
**What it verifies:** All 8 test cases pass, covering tool existence, privacy isolation, sorting, field completeness, no-input enforcement, error handling, and unknown employee handling.

**Expected outcome:** `8 passed` in the summary line

### 2. Manual tool check for E017: `uv run tools_check.py --as E017`
**What it verifies:** Employee E017 sees only their own claim (EXP-0033)

**Expected outcome:** Output shows 1 claim with claim_id "EXP-0033" and employee_id "E017"

### 3. Manual tool check for E012: `uv run tools_check.py --as E012`
**What it verifies:** Employee E012 sees their two claims in correct order (newest first)

**Expected outcome:** Output shows 2 claims with claim_ids ["EXP-0031", "EXP-0027"] in that order

### 4. Full system check: `uv run check.py`
**What it verifies:** All existing functionality still works (environment, chat page, endpoints, Gemini, LangSmith, handler, handbook index)

**Expected outcome:** All 8 checks show PASS

## What Will NOT Be Done

### Out of Scope for Module 3a

1. **Agent logic to decide when to call this tool** — This is Module 3b's work. The tool exists but won't be called from the chat page until the agent is built.

2. **Caching or performance optimization** — With 6 claims total and 1-2 per employee, reading the CSV each time is fast enough. Caching would add complexity without benefit.

3. **Data validation or enrichment** — The tool returns CSV data as-is. If the CSV has invalid dates or amounts, the tool passes them through. Data quality is assumed to be handled at the data source.

4. **Employee existence validation** — The tool doesn't check if the asker_id exists in `employees.csv`. An unknown employee simply gets an empty list, per FR7 and the test.

5. **Additional test file** — The locked tests are comprehensive. No extra tests are needed.

6. **Error handling for malformed CSV** — If the CSV is corrupted or has wrong columns, Python's csv module will raise an exception. This is acceptable: it indicates a data integrity problem that should be fixed at the source.

## Work Order

1. Add the empty Pydantic input model
2. Write the `_read_claims_for()` helper function
3. Write the `get_my_expense_claims()` tool function with `@mcp.tool()` decorator
4. Run all tests and verify success criteria

This is one unit of work taking approximately 50-70 lines of code in a single file.
