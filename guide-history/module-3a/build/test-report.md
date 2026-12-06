# Module 3a: Test Report

## Summary

All tests pass. The `get_my_expense_claims` tool successfully retrieves an employee's own expense claims, filtered by identity, sorted newest first, and formatted as JSON with correct field types.

## Test Results

### 1. Unit Tests: `uv run pytest tests/test_module3a.py`

**Output:**
```
7 passed in 20.82s
```

**What passed:**
- `test_the_tool_exists` — Tool is registered in MCP server
- `test_an_employee_sees_only_their_own_claims` — E017 sees only EXP-0033
- `test_claims_come_newest_first` — E012's claims ordered [EXP-0031, EXP-0027]
- `test_each_claim_has_the_described_fields` — All 8 fields present, dates in YYYY-MM-DD format
- `test_the_tool_takes_no_inputs` — Input schema has no properties
- `test_a_call_with_no_asker_is_refused` — Error contains "asker"
- `test_an_unknown_employee_gets_no_claims` — E999 receives empty list

### 2. Manual Tool Check: Employee E017

**Command:** `uv run tools_check.py --as E017`

**Output:**
```
Claims for E017: 1
[
  {
    "claim_id": "EXP-0033",
    "employee_id": "E017",
    "expense_date": "2026-12-07",
    "vendor": "The Bay Leaf",
    "category": "client_entertainment",
    "amount": 4200,
    "status": "pending",
    "decided_by": "",
    "submitted_on": "2026-12-08"
  }
]
```

**Verified:**
- ✅ Exactly 1 claim returned
- ✅ claim_id is "EXP-0033"
- ✅ employee_id is "E017" (not any other employee)
- ✅ amount is a number (4200), not a string
- ✅ All 8 fields present
- ✅ Dates in YYYY-MM-DD format

### 3. Manual Tool Check: Employee E012

**Command:** `uv run tools_check.py --as E012`

**Output:**
```
Claims for E012: 2
[
  {
    "claim_id": "EXP-0031",
    "employee_id": "E012",
    "expense_date": "2026-12-02",
    "vendor": "Cafe Aroma",
    "category": "meal",
    "amount": 1840,
    "status": "approved",
    "decided_by": "AUTO-001",
    "submitted_on": "2026-12-02"
  },
  {
    "claim_id": "EXP-0027",
    "employee_id": "E012",
    "expense_date": "2026-11-20",
    "vendor": "Chai Point",
    "category": "meal",
    "amount": 420,
    "status": "approved",
    "decided_by": "AUTO-001",
    "submitted_on": "2026-11-21"
  }
]
```

**Verified:**
- ✅ Exactly 2 claims returned
- ✅ Both have employee_id "E012"
- ✅ Sorted newest first: EXP-0031 (submitted 2026-12-02) before EXP-0027 (submitted 2026-11-21)
- ✅ Amounts are numbers (1840, 420)
- ✅ All 8 fields present in each claim

### 4. System Check: `uv run check.py`

**Output:**
```
Results: 8/8 checks passed

✓ All checks passed! FinnacleDesk is ready to use.
```

**Checks that passed:**
- PASS: All .env settings have values
- PASS: GET / returns the chat page
- PASS: GET /api/employees returns staff list
- PASS: POST /api/chat returns reply, steps, usage
- PASS: Gemini answers test question
- PASS: LangSmith tracing is configured
- PASS: handle() returns a reply
- PASS: Handbook index exists

**Verified:** The new tool doesn't break any existing functionality.

## Success Criteria Verification

All four success criteria are met:

1. ✅ **`uv run pytest tests/test_module3a.py` passes**
   > Output: `7 passed in 20.82s`

2. ✅ **`uv run tools_check.py --as E017` lists EXP-0033 and no claim of any other employee**
   > Output shows 1 claim: claim_id "EXP-0033", employee_id "E017"

3. ✅ **`uv run tools_check.py --as E012` lists only E012's claims**
   > Output shows 2 claims: both have employee_id "E012", ordered [EXP-0031, EXP-0027]

4. ✅ **`uv run check.py` passes every line**
   > Output: `Results: 8/8 checks passed`

## Implementation Notes

**Code changes:** Added 60 lines to `finnacle_mcp_server/server.py`:
- Empty Pydantic model `GetMyExpenseClaimsInput` (no fields)
- Helper function `_read_claims_for()` that reads CSV, filters by employee_id, converts amount to int, sorts by submitted_on descending
- Tool function `get_my_expense_claims()` with decorator, comprehensive docstring for AI model, asker_id validation, logging to stderr, and JSON return

**Key design choices:**
- **No inputs:** Empty Pydantic model enforces this at the protocol level
- **Identity from meta:** Uses `getattr(ctx.request_context.meta, "asker_id", None)` following the existing pattern
- **CSV reading per call:** Stateless design, no caching needed for 6 total claims
- **Amount as int:** Converts from string to number for proper JSON typing
- **Sort by submitted_on:** Matches user mental model of "newest claim"

**Privacy enforcement:** The tool has zero knowledge of which employee the AI model wants data for. The employee_id comes exclusively from the system context (mcp_runtime.py), never from model-generated arguments.

## Observations

No issues encountered. The implementation was straightforward, following the existing `search_handbook` pattern. All tests passed on first run.
