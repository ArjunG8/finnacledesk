# Module 3a: Requirements

## Goal

Add an MCP tool `get_my_expense_claims` to the FinnacleDesk server that returns an employee's own expense claims as JSON, sorted newest first. This tool enables the AI agent (in Module 3b) to answer questions about an employee's submitted expenses.

## Functional Requirements

### FR1: Tool Declaration
The tool is declared in `finnacle_mcp_server/server.py` using the `@mcp.tool()` decorator, following the same pattern as `search_handbook`.

**Test:** `test_the_tool_exists()` confirms the tool appears in the MCP server's tool list.

### FR2: No User-Provided Inputs
The tool accepts zero parameters. It uses an empty Pydantic model for input validation, ensuring the AI model has no way to specify which employee's claims to retrieve.

**Test:** `test_the_tool_takes_no_inputs()` verifies the tool's input schema has no properties.

### FR3: Identity from System Context
The tool reads who is asking from `ctx.request_context.meta.asker_id` using `getattr(ctx.request_context.meta, "asker_id", None)`. This value comes from the system runtime (`mcp_runtime.py`), never from the AI model's arguments.

**Test:** `test_a_call_with_no_asker_is_refused()` confirms calls without `asker_id` in meta are rejected with an error mentioning "asker".

### FR4: Privacy Isolation
The tool returns only the claims where `employee_id` matches the `asker_id` from the request context. An employee never sees another employee's claims, regardless of what the AI model requests.

**Test:** `test_an_employee_sees_only_their_own_claims()` verifies E017 receives only claim EXP-0033 (their own claim).

### FR5: Newest First Sorting
Claims are sorted by `submitted_on` date in descending order (most recent submission first).

**Test:** `test_claims_come_newest_first()` confirms E012's claims are returned as [EXP-0031, EXP-0027], matching their submission order.

### FR6: Complete Claim Data
Each claim in the returned JSON array includes all fields from the CSV: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount`, `status`, `decided_by`, and `submitted_on`.

**Test:** `test_each_claim_has_the_described_fields()` checks that all 8 fields are present and dates are in YYYY-MM-DD format.

### FR7: Unknown Employee Handling
If the `asker_id` doesn't match any employee in the data, the tool returns an empty list `[]` without raising an error.

**Test:** `test_an_unknown_employee_gets_no_claims()` verifies employee ID E999 receives an empty list.

### FR8: Clear Tool Description
The tool's docstring describes for the AI model: what it returns (JSON array of claims), each field and its format (dates as YYYY-MM-DD, amounts in rupees as numbers), and that it takes no input.

**Test:** Manual review of the docstring during code review.

## Guardrails

### G1: No Cross-Employee Data Leakage
**Risk:** The AI model attempts to retrieve another employee's claims by manipulating the tool call.

**Mitigation:** The tool accepts no parameters. The employee ID is read exclusively from `ctx.request_context.meta.asker_id`, which the runtime controls and the model cannot override.

**Enforcement:** The input schema is an empty Pydantic model. The tool filters the CSV data to match only the asker's `employee_id`.

**Test:** `test_an_employee_sees_only_their_own_claims()` and `test_the_tool_takes_no_inputs()` verify this guardrail.

### G2: No Output Pollution
**Risk:** Logging or print statements break the MCP protocol, which uses stdout for structured communication.

**Mitigation:** All logging uses `logger.info()` which writes to stderr, not stdout. No `print()` statements are used in the tool code.

**Enforcement:** Code review and testing with `tools_check.py`, which would fail if stdout is polluted.

**Test:** Successful execution of `tools_check.py --as E017` and `tools_check.py --as E012` confirms clean protocol communication.

### G3: Clear Error on Missing Caller Identity
**Risk:** A tool call without `asker_id` in meta could fail silently or return all claims.

**Mitigation:** The tool checks if `asker_id` is `None` and raises a clear error message mentioning that the asker is missing.

**Enforcement:** Explicit check: `if asker_id is None: raise ValueError("...")`.

**Test:** `test_a_call_with_no_asker_is_refused()` verifies the error contains "asker".

### G4: Data File Availability
**Risk:** Missing `expense_claims.csv` causes a confusing error or silent failure.

**Mitigation:** If the file doesn't exist, Python's `open()` raises `FileNotFoundError` with a clear message including the file path.

**Enforcement:** No try-except wrapper around file reading that would hide the error.

**Test:** The existing tests assume the file exists; if it's missing, the test suite will fail with a clear file-not-found error.

## Success Criteria

The requirement is met when:

1. `uv run pytest tests/test_module3a.py` — all 8 tests pass
2. `uv run tools_check.py --as E017` — returns exactly claim EXP-0033
3. `uv run tools_check.py --as E012` — returns exactly claims EXP-0031 and EXP-0027
4. `uv run check.py` — all checks pass (environment, endpoints, Gemini, LangSmith, handler, handbook index)

Each guardrail is verified by at least one test case or runtime check.
