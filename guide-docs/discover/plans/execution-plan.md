# Execution Plan: Module 4 Claim Decision Rules

## Files to Change

### claim_rules.py
Replace the `raise NotImplementedError` in `decide_claim()` with the implementation of three rules:

1. **FIN-001 meal limit check**: Look up the employee's grade in `rules["meal_limit"]`. If the grade is not found (empty string or missing key), the check fails. If found, compare the claim amount to the limit.

2. **FIN-003 deadline check**: Parse the claim's `expense_date` string to a date object, calculate `(today - expense_date).days`, and compare to `rules["max_age_days"]`.

3. **FIN-008 duplicate check**: Build a set of normalized (vendor, date) tuples from `earlier_claims`. Normalize by converting vendor to uppercase and collapsing multiple spaces to one. Check if the current claim's normalized (vendor, date) is in the set.

After running all three checks, determine the decision:
- If FIN-008 fails (duplicate found), return `{"decision": "refused", "decided_by": "FIN-008", "checks": [...]}`
- Else if FIN-003 fails (past deadline), return `{"decision": "refused", "decided_by": "FIN-003", "checks": [...]}`
- Else if FIN-001 fails or grade has no limit, return `{"decision": "manager_review", "decided_by": "", "checks": [...]}`
- Else (all pass), return `{"decision": "approved", "decided_by": "AUTO-001", "checks": [...]}`

## Tests to Run

1. `uv run pytest tests/test_module4.py` - must pass all 11 tests
2. `uv run pytest` - must pass all tests including earlier modules
3. `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` - must show "Approved automatically (AUTO-001)"
4. `uv run check.py` - must pass all checks

## What We Will Not Do

- **Not changing** test_module4.py (it's locked)
- **Not changing** claim_decision.py, receipt_reader.py, or any other given files
- **Not adding** new files (unless we want extra tests, which we'll add in a separate file)
- **Not adding** features beyond the three rules (no logging, no validation of input format beyond what's needed)
- **Not optimizing** prematurely (the set-based duplicate check is already efficient)

## Work Units

This is one unit of work:
1. Implement the three rule checks in `decide_claim()`
2. Run all four test commands
3. Fix any failures
4. Verify with the checklist
