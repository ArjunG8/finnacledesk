# Module 2 Audit Trail

## Start, 2026-12-05T16:19:49Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how retrieval-augmented generation (RAG) works, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Module 1 works: every message reaches `handle(message, asker)` in `handler.py`, which asks Gemini and shows the reply with its token counts.

In this module the desk answers Finance questions from the company's handbook instead of from Gemini's memory. A finance team must be able to check every answer, so the desk finds the handbook rules closest to the question, gives them to Gemini, and shows as sources only the rules that the search really found. A rule ID that Gemini makes up, such as FIN-099, must never appear as a source.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `build_index.py`: downloads the handbook (falling back to the saved copy in `handbook/`), cleans it, embeds each rule with Gemini (one `types.Content` per text) and stores it in Chroma. Only `split_into_rules()` is yours; it uses the given `RULE_ID_PATTERN`.

- `handbook_search.py`: `open_collection()` opens the index, and `embed_question()` turns a question into a vector. `search()` and `found_rule_ids()` are yours.

- `handler.py`: searches the handbook, gives the passages to Gemini, and uses `found_rule_ids()` to decide which rules to show as sources.

- `tests/test_module2.py`: the tests your work must pass. They use the saved handbook, a fake embedder and a throwaway index, so they need no key. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill three functions, as their docstrings describe:

1. `split_into_rules(text)` in `build_index.py`: one passage per rule, with rule_id, title, text and full_content.

2. `search(question)` in `handbook_search.py`: the TOP_K closest passages, best first, each with a score from 0 to 1.

3. `found_rule_ids(reply, passages)` in `handbook_search.py`: the rule IDs the reply names that the search found, in the order the reply first names them.

</task>

<rules>

- A rule's text runs from the end of its heading to the start of the next heading, so no rule swallows the next one.

- The score is 1 minus the cosine distance that Chroma returns, kept between 0 and 1.

- `found_rule_ids()` is plain Python: no AI call. An ID the search didn't find is never returned.

- Don't change the given helpers, the download or the embedding, and keep `chromadb` at 1.5.9 as pinned. If you think a version is wrong, check PyPI rather than your memory.

- Keys stay in `.env`; never print them.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module2.py` passes (the live test is skipped).

2. `uv run build_index.py` ends with "Rules indexed: 12".

3. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, and its citations list only FIN-001 or other rules the reply names.

4. `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099.

5. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the three functions; suggest anything more at the end in one line instead of building it.

</how_we_work>
```

**Done:** Read G.U.I.D.E. workflow, existing code files, test file, checklist, and handbook sample. Created guide-docs structure and guide-state.md.

**Decision:** Starting Requirements stage. Will prepare verification questions next.

## Requirements verification, 2026-12-05T16:34:42Z
**Student said:** "I have written and saved"

**Done:** Student answered all 6 verification questions, choosing option A for each (strip whitespace, clamp scores, case-sensitive word-boundary matching, first-mention order with no duplicates, return empty list for no results, return available results up to TOP_K). All assumptions confirmed.

**Decision:** Answers received. Writing requirements.md next.

## Requirements approval, 2026-12-05T16:36:26Z
**Student said:** "approved"

**Done:** Requirements document approved. Contains goal, 3 functional requirements (split handbook, search by similarity, filter citations), 4 guardrails, and testing table mapping requirements to tests.

**Decision:** Moving to Execution Plan stage.

## Execution plan approval, 2026-12-05T16:39:13Z
**Student said:** "approved"

**Done:** Execution plan approved. Plan covers 3 functions to change (split_into_rules, search, found_rule_ids), tests to run, and explicitly lists what will NOT change.

**Decision:** Moving to Code Generation Plan stage.

## Code generation plan approval, 2026-12-05T16:41:46Z
**Student said:** "approved"

**Done:** Code generation plan approved. Plan has 6 steps with 32 checkboxes covering implementation of 3 functions, unit tests, index building, integration tests, and quality checks.

**Decision:** Starting code implementation. Will tick checkboxes as each step completes.

## Code and test run complete, 2026-12-05T17:06:18Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 2: answers from the handbook\"."

**Done:** Implemented all three functions (split_into_rules, search, found_rule_ids). All tests pass: 6 unit tests passed, 1 skipped. Build index succeeded with 12 rules. Integration tests confirmed FIN-001 cited correctly and FIN-099 filtered out. Code quality check: 8/8 passed.

**Decision:** Moving to Finish stage. Will update audit, check for keys, and commit.

## Finish, 2026-12-05T17:06:51Z

**Module 2 Complete: RAG over the handbook**

**What was built:**
- Implemented `split_into_rules()` in build_index.py: Parses handbook into 12 rule passages using regex, extracting rule_id, title, text, and full_content for each rule
- Implemented `search()` in handbook_search.py: Embeds questions, queries Chroma index, returns TOP_K passages with scores (1 - cosine_distance, clamped to [0, 1])
- Implemented `found_rule_ids()` in handbook_search.py: Filters reply citations to only rule IDs the search actually found, in first-mention order with no duplicates

**How RAG works:**
1. **Retrieval:** User question is embedded as a vector, and we find the 5 most semantically similar handbook rules using cosine similarity
2. **Augmentation:** Found rules are given to Gemini as context, so it answers from the handbook instead of general knowledge
3. **Generation:** Gemini writes the reply, and we filter citations to show only rules the search found—never hallucinated IDs like FIN-099

**Testing results:**
- Unit tests: 6 passed, 1 skipped (live test)
- Index build: 12 rules indexed successfully
- Meal question: Correctly cites FIN-001, citations list only contains FIN-001
- FIN-099 question: No citation shown for non-existent rule
- Code quality: 8/8 checks passed

**Files modified:**
- build_index.py: Added split_into_rules() function
- handbook_search.py: Added search() and found_rule_ids() functions
- guide-docs/: All requirements, plans, and audit documentation

**Success criteria met:**
✅ pytest tests pass (6 passed, 1 skipped)
✅ build_index.py ends with "Rules indexed: 12"
✅ Meal question cites FIN-001 correctly
✅ FIN-099 filtered out (no citation shown)
✅ check.py passes all 8 checks

**Next:** Stage files, check for keys, and commit.

## Commit, 2026-12-05T17:12:07Z

**Key check result:** No keys found in staged files (command returned no matches)

**Staged files:**
- build_index.py
- guide-docs/audit.md
- guide-docs/build/plans/code-generation-plan.md
- guide-docs/build/test-report.md
- guide-docs/discover/plans/execution-plan.md
- guide-docs/discover/requirements/requirement-verification-questions.md
- guide-docs/discover/requirements/requirements.md
- guide-docs/guide-state.md
- handbook_search.py

**Commit:** fdb299c "Module 2: answers from the handbook"
- 9 files changed, 735 insertions(+), 3 deletions(-)

**Working directory:** Clean (no uncommitted changes to tracked files)

**Module 2 complete.**
