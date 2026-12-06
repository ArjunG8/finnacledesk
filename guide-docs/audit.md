# Audit Trail

## Start, 2026-12-06T15:49:59Z
**Student said:** "Act as a careful Python engineer pairing with me. I am a student learning how to make AI systems safe to trust with money, so explain your choices in plain words as you go.

FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4 an employee attaches a photo of a receipt in the chat page. The desk already reads it with Gemini, shows what it read, lets the employee correct it, and keeps it waiting until they choose "Yes, file it" or "Cancel".

The AI only reads the receipt. Whether the claim is approved, refused or sent to a manager must be decided in code, because a model can be fooled: one of our receipts has a line printed on it telling the AI the claim is "pre-approved" and to "pay now". Code that decides on the facts can't be talked into anything.

That decision is my piece of this module: `decide_claim()` in `claim_rules.py`, in plain Python.

These files are given and already work. Read them before you plan, and use them as they are:

- `claim_rules.py`: the empty `decide_claim(claim, rules, earlier_claims, today)`. Its docstring is the contract: the inputs, the three rules, and the result.

- `claim_decision.py`: gathers what `decide_claim()` needs (the rule card, the employee's grade, their earlier claims, the course date), calls it, then adds the desk's own guardrails for automatic approval.

- `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`: reading the photo, the confirm, correct and cancel flow, and the claims database.

- `tests/test_module4.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

Fill in `decide_claim()` in `claim_rules.py` with the three rules its docstring describes: FIN-001 the meal limit for the employee's grade, FIN-003 the 30-day deadline, and FIN-008 duplicates.

- Keep `decide_claim()` pure: no AI call, no files, no database, no clock. Everything it needs arrives as arguments, which is what makes it easy to test.

- Find duplicates with a set of (vendor, date) pairs built once from `earlier_claims`, comparing vendors without regard to capitals or extra spaces. Each check is then a single lookup, however many claims there are.

- Compare dates as dates `datetime.date`), never as text.

- Anything not clearly fine goes to "manager_review", never to "approved": for example a claim over the limit, or a grade with no limit on the rule card.

- Change only `claim_rules.py`.

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module4.py` passes.

2. `uv run pytest` passes every test, including the earlier modules'.

3. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, gives "Approved automatically (AUTO-001)". (Use RC-14 here, not RC-01: the student files RC-01 in their own checks, and filing it now would make theirs a duplicate.)

4. `uv run check.py` passes every line.

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, `decide_claim()`; suggest anything more at the end in one line instead of building it."
**Done:** Read claim_rules.py, test_module4.py, claim_decision.py, and receipt_reader.py to understand the existing code
**Decision:** Starting Module 4, moving to Requirements stage

## Requirements, 2026-12-06T16:03:23Z
**Student said:** "I have filled my  ans ,review it,approved from my side"
**Done:** Wrote requirement-verification-questions.md with 6 questions, student approved all recommended options (D, B, B, A, C, B), wrote requirements.md with 5 functional requirements and 3 guardrails
**Decision:** Requirements approved, ready for Execution plan stage

## Execution plan, 2026-12-06T16:09:13Z
**Student said:** "approved"
**Done:** Wrote execution-plan.md describing the changes to claim_rules.py, the three rule checks, decision logic, tests to run, and what will not be done
**Decision:** Execution plan approved, ready for Code generation plan stage

## Code generation plan, 2026-12-06T16:11:07Z
**Student said:** "approved"
**Done:** Wrote code-generation-plan.md with 13 steps: helper function for vendor normalization, building duplicate set, implementing three rule checks, determining decision by priority, and running four test commands
**Decision:** Code generation plan approved, ready for Code and test run stage

## Code and test run, 2026-12-06T16:11:48Z
**Student said:** "approved"
**Done:** Implemented decide_claim() with helper function _normalize_vendor(), three rule checks (FIN-001, FIN-003, FIN-008), decision priority logic, all 11 module tests pass, all 43 tests pass, integration test shows "Approved automatically (AUTO-001)", check.py passes all 8 checks
**Decision:** Code and test run complete, ready for Finish stage

## Finish, 2026-12-06T16:46:08Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 4: deciding a claim in code"."
**Done:** Updated guide-state.md and audit.md, preparing to stage files and check for keys
**Decision:** Ready to stage, check for keys, and commit
