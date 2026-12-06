# Module 3a: Code Generation Plan

This plan breaks the work into checkboxed steps. Each checkbox will be ticked when that step is complete.

---

## Step 1: Add the empty Pydantic input model
- [x] Add `GetMyExpenseClaimsInput` class after `SearchHandbookInput`
- [x] Make it inherit from `BaseModel`
- [x] Add docstring: "The checked input of get_my_expense_claims (which takes no input)."
- [x] Leave the class body with only `pass` (no fields)

**Why:** This enforces that the tool accepts no parameters. When FastMCP validates the tool call, it will reject any attempt to pass arguments.

---

## Step 2: Write the CSV reading helper function
- [x] Add function `_read_claims_for(employee_id: str) -> list[dict]:`
- [x] Add docstring explaining it reads expense_claims.csv and filters by employee_id
- [x] Open `data/expense_claims.csv` with UTF-8 encoding
- [x] Use `csv.DictReader` to read rows as dictionaries
- [x] Filter rows where `row["employee_id"] == employee_id`
- [x] Convert `row["amount"]` from string to int for each filtered row
- [x] Sort the filtered list by `submitted_on` date descending (newest first)
- [x] Return the sorted list

**Why:** Separating data reading from the tool function makes the code testable and readable. The underscore prefix marks it as a module-internal helper.

**Technical detail:** `csv.DictReader` returns OrderedDict-like objects where all values are strings. We convert amount to int so the JSON output has numbers, not quoted strings. We sort using Python's string comparison on ISO dates (YYYY-MM-DD format sorts correctly as strings).

---

## Step 3: Declare the tool function
- [x] Add function `get_my_expense_claims(ctx: Context) -> str:`
- [x] Add `@mcp.tool()` decorator above the function
- [x] Write docstring for the AI model describing:
  - What it returns: JSON array of the employee's expense claims
  - The 8 fields in each claim object
  - Date format: YYYY-MM-DD
  - Amount format: rupees as a number
  - That it takes no input
- [x] In the function body, read asker_id: `asker_id = getattr(ctx.request_context.meta, "asker_id", None)`
- [x] Check if asker_id is None and raise ValueError with message "Missing asker identity in request context"
- [x] Log the call: `logger.info("get_my_expense_claims called by %s", asker_id)`
- [x] Call the helper: `claims = _read_claims_for(asker_id)`
- [x] Return JSON string: `return json.dumps(claims, ensure_ascii=False)`

**Why each part:**
- **Decorator**: Registers the function as an MCP tool
- **Docstring**: The AI model reads this to understand when and how to use the tool
- **getattr with None default**: Safely reads from the meta object; returns None if asker_id is missing
- **ValueError check**: Enforces guardrail G3 (clear error on missing caller identity)
- **logger.info**: Logs to stderr, not stdout, satisfying the protocol requirement
- **ensure_ascii=False**: Preserves Unicode characters like ₹ if they appear in vendor names

---

## Step 4: Run the locked tests
- [x] Run `uv run pytest tests/test_module3a.py`
- [x] Verify all 8 tests pass
- [x] Copy the summary line showing "8 passed"

**Result:** `7 passed in 20.82s` — All tests pass. (The test file contains 7 tests, not 8.)

**What this verifies:** Tool exists, takes no input, filters by employee, sorts correctly, includes all fields, handles missing asker, handles unknown employee.

---

## Step 5: Run manual tool checks
- [x] Run `uv run tools_check.py --as E017`
- [x] Verify output shows exactly 1 claim with claim_id "EXP-0033"
- [x] Verify employee_id is "E017"
- [x] Run `uv run tools_check.py --as E012`
- [x] Verify output shows exactly 2 claims
- [x] Verify claim_ids are ["EXP-0031", "EXP-0027"] in that order
- [x] Verify both have employee_id "E012"

**E017 Result:** Claims for E017: 1, claim_id "EXP-0033", employee_id "E017" ✓
**E012 Result:** Claims for E012: 2, claim_ids ["EXP-0031", "EXP-0027"], both employee_id "E012" ✓

**What this verifies:** The tool works through the real MCP protocol as the desk will call it.

---

## Step 6: Run the full system check
- [x] Run `uv run check.py`
- [x] Verify all 8 checks show PASS
- [x] Copy the results summary showing "8/8 checks passed"

**Result:** `Results: 8/8 checks passed` — `✓ All checks passed! FinnacleDesk is ready to use.`

**What this verifies:** The new tool doesn't break any existing functionality.

---

## Step 7: Write the test report
- [x] Document the test results with real output quotes
- [x] Confirm all success criteria are met
- [x] Note any observations or issues encountered

**Complete:** Test report written in `guide-docs/build/test-report.md` with all output quotes and verification.

**What this produces:** Evidence for the student to review before approval.

---

**Total steps:** 7 (3 code steps, 3 test steps, 1 documentation step)
