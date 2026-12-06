# Requirements: Module 4 Claim Decision Rules

## Goal

Implement `decide_claim()` in `claim_rules.py` to enforce three expense rules in plain Python code that cannot be manipulated by prompt injection or AI behavior. The function takes a claim and returns a decision (approved, refused, or manager_review) based on meal limits, deadlines, and duplicate detection.

## Functional Requirements

### FR-1: FIN-001 Meal Limit Check
Check the claim amount against the meal limit for the employee's grade. If the grade has no known limit in the rules dictionary, or if the amount exceeds the limit, the check fails.

**Test:** A grade 3 employee with a ₹2,500 claim passes; ₹2,501 fails and goes to manager_review. An empty grade "" goes to manager_review.

### FR-2: FIN-003 Deadline Check
Check that the expense date is at most `max_age_days` (30 days) old. Calculate age as `(today - expense_date).days`. An expense exactly 30 days old passes; 31 days old fails and is refused with decided_by "FIN-003".

**Test:** With today as 2026-12-09, expense date 2026-11-09 (30 days) passes; 2026-11-08 (31 days) is refused.

### FR-3: FIN-008 Duplicate Detection
Refuse claims that duplicate an earlier claim by the same employee: same vendor and same expense date. Normalize vendors by converting to uppercase and collapsing multiple spaces to single spaces, so "Cafe  Aroma " matches "CAFE AROMA". Build a set of normalized (vendor, date) pairs once from `earlier_claims`, then check the current claim with a single set lookup.

**Test:** An earlier claim for "CAFE AROMA" on 2026-12-07 makes a new claim for "Cafe  Aroma " on the same date refused with decided_by "FIN-008". Same vendor on a different date is not a duplicate.

### FR-4: Decision Priority
When multiple rules fail, return the highest-priority refusal: FIN-008 (duplicate) > FIN-003 (deadline). If FIN-001 fails but the others pass, return manager_review, not refused. Approve only when all three rules pass.

**Test:** A duplicate claim that is also past the deadline is refused by FIN-008, not FIN-003.

### FR-5: Complete Check Results
Return all three checks in the checks list, in order [FIN-001, FIN-003, FIN-008], with descriptive "checked" text explaining what was compared. Run all checks even when one fails, to provide complete audit information.

**Test:** Every result includes three checks with rule_id, name, checked (a string), and passed (boolean).

## Guardrails

**G-1: Pure function, no external calls:** `decide_claim()` must not call the AI, read files, query the database, or check the system clock. Everything it needs arrives as arguments. This makes the function deterministic, testable, and immune to prompt injection attacks.

**G-2: Conservative approval:** Approve only when all three rules clearly pass. Anything unclear or over the limit goes to manager_review, never to automatic approval. Unknown grades, missing data, or amounts over the limit all require human review.

**G-3: Refusal only for explicit violations:** Refuse (decided_by FIN-003 or FIN-008) only when a rule explicitly fails: past the deadline or a confirmed duplicate. If a claim is merely questionable (over limit, unknown grade), send it to manager_review instead.

## How Requirements Will Be Tested

1. **Unit tests in test_module4.py** cover all three rules, edge cases (exactly at limit, exactly 30 days old), priority (duplicate beats deadline), and different grades. These tests pass when `decide_claim()` correctly enforces each rule.

2. **Integration test** via `uv run ask.py --receipt receipts/RC-14.png --as E012` followed by "Yes, file it" confirms the function works in the full flow and returns "Approved automatically (AUTO-001)".

3. **Code quality check** via `uv run check.py` confirms the implementation follows project conventions.

4. **All prior module tests** (`uv run pytest`) pass, ensuring no regressions.
