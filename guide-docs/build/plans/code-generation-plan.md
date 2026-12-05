# Module 2: Code Generation Plan

This plan breaks the work into small, testable steps. Each checkbox will be ticked as the step is completed.

## Step 1: Implement `split_into_rules()` in build_index.py
- [x] Read and understand the existing `RULE_ID_PATTERN` regex and handbook structure
- [x] Use `re.finditer()` to find all rule headings with their positions in the text
- [x] Loop through matches to extract rule_id (group 1) and title (group 2)
- [x] For each rule, slice text from end of current heading to start of next heading (or end of text)
- [x] Strip leading/trailing whitespace from each rule's text
- [x] Build full_content string as `f"{rule_id} {title}\n\n{text}"`
- [x] Create dict for each rule with rule_id, title, text, and full_content
- [x] Return the list of rule dicts
- [x] Run `uv run pytest tests/test_module2.py -k split` to verify tests 1-2 pass

## Step 2: Implement `search()` in handbook_search.py
- [x] Call `embed_question(question)` to get the question vector
- [x] Call `open_collection()` to get the Chroma collection
- [x] Query collection with `collection.query(query_embeddings=[vector], n_results=TOP_K)`
- [x] Extract ids, distances, and metadatas from the query result
- [x] Loop through results and build passage dicts
- [x] For each passage, copy metadata fields (rule_id, title, text, source)
- [x] Calculate score as `max(0, min(1, 1 - distance))` and add to passage dict
- [x] Return the list of passage dicts
- [x] Run `uv run pytest tests/test_module2.py -k search` to verify tests 3-4 pass

## Step 3: Implement `found_rule_ids()` in handbook_search.py
- [x] Create set of valid rule IDs from passages: `{p["rule_id"] for p in passages}`
- [x] Use `RULE_ID.findall(reply)` to find all rule IDs mentioned in the reply
- [x] Create result list to track found IDs in order
- [x] Loop through found IDs, keeping only those in the valid set
- [x] Skip duplicates (check if ID already in result list before adding)
- [x] Return the result list maintaining first-mention order
- [x] Run `uv run pytest tests/test_module2.py` to verify all tests pass (except skipped live test)

## Step 4: Build the index with real data
- [x] Run `uv run build_index.py` to build the full index with all 12 rules
- [x] Verify output ends with "Rules indexed: 12"
- [x] Check that `chroma_data/` directory is created with the index

## Step 5: Integration testing with ask.py
- [x] Run `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify the response cites FIN-001
- [x] Verify citations list only contains rule IDs mentioned in the reply
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] Verify no citation for FIN-099 appears (since it doesn't exist in handbook)

## Step 6: Quality checks
- [x] Run `uv run check.py` to verify code quality
- [x] Verify all lines pass
- [x] Review that no given files were modified (handler.py, main.py, etc.)

---

**Total steps:** 6 major steps with 32 checkboxes

**Next:** After approval, I'll implement the code, ticking each checkbox as I complete it.
