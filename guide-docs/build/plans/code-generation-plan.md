# Code Generation Plan: Module 4

## Steps

- [x] **Step 1:** Create a helper function `_normalize_vendor(vendor: str) -> str` that converts the vendor string to uppercase and collapses multiple consecutive spaces to single spaces, then strips leading/trailing spaces. This keeps the normalization logic in one place.

- [x] **Step 2:** Build the duplicate detection set at the start of `decide_claim()`. Iterate through `earlier_claims`, normalize each vendor, parse each expense_date string to a date object, and add the tuple `(normalized_vendor, date)` to a set.

- [x] **Step 3:** Implement FIN-001 meal limit check. Look up `claim["grade"]` in `rules["meal_limit"]`. If the grade is empty string or not in the dictionary, the check fails (`passed=False`). If found, compare `claim["amount"]` to the limit: passes if amount <= limit. Store the check result with descriptive "checked" text showing the amount, grade, and limit (or "no limit found" if grade missing).

- [x] **Step 4:** Implement FIN-003 deadline check. Parse `claim["expense_date"]` from "YYYY-MM-DD" string to a `datetime.date` object using `datetime.date.fromisoformat()`. Calculate age in days as `(today - expense_date).days`. The check passes if age <= `rules["max_age_days"]`. Store the check result with "checked" text showing the expense date, age in days, and the limit.

- [x] **Step 5:** Implement FIN-008 duplicate check. Normalize the current claim's vendor, parse its expense_date to a date, and check if the tuple `(normalized_vendor, date)` exists in the set built in Step 2. The check passes if the tuple is NOT in the set (not a duplicate). Store the check result with "checked" text showing whether a matching claim was found.

- [x] **Step 6:** Build the checks list with all three check dictionaries in order: FIN-001, FIN-003, FIN-008. Each check dict has keys: `rule_id`, `name`, `checked`, `passed`.

- [x] **Step 7:** Determine the decision and decided_by based on priority:
  - If FIN-008 failed (duplicate): `decision="refused"`, `decided_by="FIN-008"`
  - Else if FIN-003 failed (deadline): `decision="refused"`, `decided_by="FIN-003"`
  - Else if FIN-001 failed (over limit or no limit): `decision="manager_review"`, `decided_by=""`
  - Else (all three passed): `decision="approved"`, `decided_by="AUTO-001"`

- [x] **Step 8:** Return the result dictionary with keys `decision`, `decided_by`, and `checks`.

- [x] **Step 9:** Remove the `raise NotImplementedError` line that was a placeholder.

- [x] **Step 10:** Run `uv run pytest tests/test_module4.py` to verify all 11 module tests pass.

- [x] **Step 11:** Run `uv run pytest` to verify all tests including earlier modules pass.

- [x] **Step 12:** Run the integration test: `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` and verify the response shows "Approved automatically (AUTO-001)".

- [x] **Step 13:** Run `uv run check.py` and verify all checks pass.
