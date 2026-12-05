# Module 2: Requirements — RAG over the handbook

## Goal

Add retrieval-augmented generation (RAG) to FinnacleDesk so it answers Finance questions using the company handbook instead of Gemini's general knowledge. The finance team must be able to verify every answer against the handbook, so the desk shows only rule IDs that the search actually found—never made-up IDs like FIN-099.

## Functional Requirements

### FR1: Split handbook into searchable rules
The system splits the finance handbook into individual rule passages. Each rule becomes one passage with:
- **rule_id**: The rule identifier (e.g., "FIN-001")
- **title**: The rule title (e.g., "Meals")
- **text**: The rule's content, from after its heading to before the next heading, with leading/trailing whitespace stripped
- **full_content**: The text that gets embedded: `"{rule_id} {title}\n\n{text}"`

The handbook has 12 rules. Each rule starts with a heading that matches the pattern `### **RULE-ID Title**` (the cleaner removes the bold markers, leaving `### RULE-ID Title`).

**Tested by:** Test `test_the_handbook_splits_into_its_12_rules` checks we get 12 rules with valid IDs. Test `test_each_rule_has_its_id_title_and_text` verifies FIN-001 contains "2,500" and doesn't swallow FIN-003's text.

### FR2: Search by semantic similarity
When a user asks a question, the system finds the TOP_K (5) most relevant handbook passages using:
1. Embedding the question as a vector (using Gemini's embedding model with RETRIEVAL_QUERY task type)
2. Querying the Chroma index (which stores passage embeddings with cosine distance metric)
3. Returning passages best-match first, each with metadata and a **score** from 0 to 1

The score is `1 - cosine_distance`, clamped to [0, 1] for safety. A score of 0.99 means the passage almost perfectly matches the question's meaning; 0.5 is moderately relevant.

**Tested by:** Test `test_the_closest_rule_comes_first` verifies FIN-003 is returned first when the fake embedder points at it, with score > 0.99. Test `test_passages_are_best_first_with_all_their_fields` checks scores are descending, in [0, 1], and all required fields are present.

### FR3: Filter citations to real rule IDs only
The system extracts rule IDs from Gemini's reply and keeps only those that the search found. If the reply mentions "FIN-099" but the search never found it, FIN-099 is not shown as a source.

The function `found_rule_ids(reply, passages)`:
- Finds all rule IDs in the reply using word-boundary regex `\b[A-Z]+-\d{3}\b` (case-sensitive)
- Keeps only IDs that appear in the passages list
- Returns them in first-mention order with no duplicates

**Tested by:** Test `test_only_rule_ids_the_search_found_are_kept` verifies FIN-099 is filtered out. Test `test_a_made_up_rule_is_never_shown_as_a_source` runs a full end-to-end check through the handler.

## Guardrails

### G1: No text swallowing
A rule's text must stop at the next rule's heading, so FIN-001 doesn't accidentally include FIN-003's content. The regex matches headings precisely, and we extract text between consecutive matches.

**Enforced by:** The `split_into_rules()` function finds all heading positions and slices text between them. The test `test_each_rule_has_its_id_title_and_text` verifies "FIN-003" is not in FIN-001's text.

### G2: Score validity
Search scores must stay between 0 and 1 so the UI and confidence logic work correctly. Even if Chroma returns unexpected values, we clamp: `max(0, min(1, 1 - distance))`.

**Enforced by:** The `search()` function clamps every score. Test `test_passages_are_best_first_with_all_their_fields` checks all scores are in [0, 1].

### G3: No hallucinated sources
A made-up rule ID must never appear in citations, even if Gemini invents it. Only rule IDs that the search actually found are shown as sources.

**Enforced by:** The `found_rule_ids()` function filters against the passages list. Handler.py uses this to build citations. Test `test_a_made_up_rule_is_never_shown_as_a_source` confirms FIN-099 is not cited when the search didn't find it.

### G4: No changes to given code
The download, embedding, storing in `build_index.py`, the helper functions in `handbook_search.py`, `handler.py`, `main.py`, the UI, and the locked test file `tests/test_module2.py` must not change. We only fill in three empty functions.

**Enforced by:** Code review during execution plan and final check.py run. The checklist confirms only allowed files changed.

## How Requirements Are Tested

| Requirement | Test Method | Pass Condition |
|-------------|-------------|----------------|
| FR1: Split into 12 rules | `test_the_handbook_splits_into_its_12_rules` | Returns 12 rules with unique valid IDs |
| FR1: Correct content per rule | `test_each_rule_has_its_id_title_and_text` | FIN-001 has "2,500", no "FIN-003" |
| FR2: Closest passage first | `test_the_closest_rule_comes_first` | FIN-003 returned first with score > 0.99 |
| FR2: Scores and fields | `test_passages_are_best_first_with_all_their_fields` | Descending scores, all in [0, 1], required fields present |
| FR3: Filter made-up IDs | `test_only_rule_ids_the_search_found_are_kept` | FIN-099 not in result when not in passages |
| FR3: End-to-end filtering | `test_a_made_up_rule_is_never_shown_as_a_source` | Handler citations exclude FIN-099 |
| G1: No text swallowing | Same as FR1 test | FIN-001 text doesn't contain FIN-003 |
| G2: Score validity | Same as FR2 test | All scores in [0, 1] |
| G3: No hallucinated sources | Same as FR3 test | Made-up IDs never cited |

Additionally:
- `uv run build_index.py` must end with "Rules indexed: 12"
- `uv run ask.py "What is my meal limit?" --as E012` must cite FIN-001
- `uv run ask.py "What does rule FIN-099 say?" --as E012` must show no citation for FIN-099
- `uv run check.py` must pass every line

---

**Word count:** ~720 words

This document defines what success looks like for Module 2. The three functions we'll write enforce these requirements and pass all tests.
