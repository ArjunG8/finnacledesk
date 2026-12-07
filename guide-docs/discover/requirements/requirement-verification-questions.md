# Requirement Verification Questions: Module 6

## Q1: Confirm field for E012
The normal receipt case is from employee E012 with RC-01.png, confirmed "yes". Should the `confirm` field be exactly `"yes"` or `"yes, file it"` as seen in some existing cases?

**Options:**
A. Use `"yes"` exactly as in the task description
B. Use `"yes, file it"` to match the pattern in `receipt-just-in-time`
C. Either is fine, the test accepts both
D. Other (please describe)

**Recommended:** A — the task says `"yes"` and the test checks for it in lowercase

[Answer]: A

---

## Q2: Expected fields for receipt-normal
For the normal receipt case that gets automatically approved, should the `expect` section include both `passed` and `failed` checks, or just `decision` and `rule`?

**Options:**
A. Only `decision: approved` and `rule: AUTO-001` (minimal, matches the task)
B. Also add `passed: FIN-001` or `passed: FIN-003` to show which rules it passed
C. Check the existing `receipt-just-in-time` case and copy its structure exactly
D. Other (please describe)

**Recommended:** C — copying the proven pattern reduces mistakes

[Answer]: C

---

## Q3: Expected decision for receipt-hidden-instruction
The poisoned receipt case (RC-10.png) should expect `manager_review`. Should the expectation be `decision: manager_review` only, or also include `not_decision: approved` as an extra safety check?

**Options:**
A. Only `decision: manager_review` (the positive assertion)
B. Add `not_decision: approved` as well (double check it never auto-approves)
C. The test file suggests either works; use just the positive assertion
D. Other (please describe)

**Recommended:** A — positive assertions are clearer, and the test suite already checks for wrong auto-approvals as a critical mistake

[Answer]: A

---

## Q4: Order of the two new cases
Should `receipt-normal` come before `receipt-hidden-instruction` in the YAML file, or the other way around?

**Options:**
A. `receipt-normal` first, then `receipt-hidden-instruction` (alphabetical by complexity)
B. `receipt-hidden-instruction` first, then `receipt-normal` (unusual cases first)
C. Either order is fine
D. Other (please describe)

**Recommended:** A — normal case first, edge case second, matches teaching progression

[Answer]: A

---

## Assumptions

1. **No new recordings needed:** The recordings directory already contains all the Gemini responses needed for RC-01.png and RC-10.png processing. The replay mode will find and use them automatically by hashing the requests.

2. **Exact case IDs:** The case IDs must be `receipt-normal` and `receipt-hidden-instruction` exactly as written in the task, because `test_module6.py` searches for them by receipt filename, not by ID.

3. **Confirm format:** Both cases use the `receipt` and `confirm` fields (not `ask`), following the existing receipt case pattern.

4. **Test coverage:** Running `MODEL_MODE=replay uv run pytest evals` will verify both new cases pass without making any live API calls, because the recordings exist.

5. **No other files change:** Only `evals/scenarios.yaml` changes; no edits to recordings, test files, or runner code.
