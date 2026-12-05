# Module 2: Execution Plan

## Overview

This module adds RAG to FinnacleDesk by filling three functions. The work is straightforward: parse handbook text, query the Chroma index, and filter citations. No new files, no infrastructure changes—just completing the placeholders in `build_index.py` and `handbook_search.py`.

## Files to Change

### 1. `build_index.py` — Add `split_into_rules()` function
**What changes:** Replace the `NotImplementedError` stub with implementation.

**What it does:** Parse the cleaned handbook text and return a list of rule dictionaries. Use `RULE_ID_PATTERN` to find each `### RULE-ID Title` heading, extract the text between headings, and build the dict structure.

**Implementation approach:**
- Use `re.finditer()` to find all heading matches with their positions
- For each match, extract rule_id (group 1) and title (group 2)
- Slice text from end of one heading to start of next heading
- Strip leading/trailing whitespace
- Build full_content as `f"{rule_id} {title}\n\n{text}"`
- Return list of dicts with rule_id, title, text, full_content

**Lines of code:** ~15 lines

---

### 2. `handbook_search.py` — Add `search()` function
**What changes:** Replace the `NotImplementedError` stub with implementation.

**What it does:** Embed the question, query Chroma, and return TOP_K passages with scores.

**Implementation approach:**
- Call `embed_question(question)` to get the question vector
- Call `open_collection()` to get the Chroma collection
- Use `collection.query(query_embeddings=[vector], n_results=TOP_K)` to search
- Extract results: ids, distances, and metadatas from the query response
- Build result dicts: copy metadata fields and add `score = max(0, min(1, 1 - distance))`
- Return list of passage dicts

**Lines of code:** ~15 lines

---

### 3. `handbook_search.py` — Add `found_rule_ids()` function
**What changes:** Replace the `NotImplementedError` stub with implementation.

**What it does:** Find rule IDs in the reply that match passages, in first-mention order.

**Implementation approach:**
- Create set of valid IDs from passages: `{p["rule_id"] for p in passages}`
- Use `RULE_ID.findall(reply)` to find all rule IDs in reply text
- Iterate through matches, keeping only those in the valid set
- Track seen IDs to avoid duplicates (use a set or check if ID already in result list)
- Return list maintaining first-mention order

**Lines of code:** ~8 lines

---

## Tests to Run

### Unit tests (automated)
Run `uv run pytest tests/test_module2.py` after implementing each function:

1. After `split_into_rules()`: Tests 1-2 should pass
2. After `search()`: Tests 3-4 should pass
3. After `found_rule_ids()`: All 6 tests should pass (the live test is skipped by default)

### Integration tests (manual)
After all functions are complete:

1. **Build the index:** `uv run build_index.py` — should end with "Rules indexed: 12"
2. **Ask a question:** `uv run ask.py "What is my meal limit?" --as E012` — should cite FIN-001
3. **Test filtering:** `uv run ask.py "What does rule FIN-099 say?" --as E012` — should show no citation for FIN-099
4. **Code quality:** `uv run check.py` — should pass every line

## What We Will NOT Do

- ❌ Change the download or embedding logic in `build_index.py`
- ❌ Modify `open_collection()` or `embed_question()` in `handbook_search.py`
- ❌ Touch `handler.py`, `main.py`, or the UI
- ❌ Change the locked test file `tests/test_module2.py`
- ❌ Add new dependencies or change `chromadb` from version 1.5.9
- ❌ Create new files for the core functions (extra test files are allowed)
- ❌ Build features beyond the three required functions

## Work Units

This module is **one work unit**: implement three small, independent functions that together enable RAG. They can be written in sequence (split → search → filter) with tests run after each.

**Estimated time:** 30-45 minutes including testing.

---

**Next stage:** After approval, we move to the Code Generation Plan, which will break this into checkboxed steps.
