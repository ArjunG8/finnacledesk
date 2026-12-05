# Module 2: Requirement Verification Questions

Before I write the requirements document, I need to clarify a few details about how the RAG system should work. Please fill in your answers below.

---

## Question 1: Handling rule text boundaries

When splitting rules, the text for rule FIN-001 runs from after its heading `### **FIN-001 Meals**` to the start of the next rule heading `### **FIN-003 Submission deadline**`. Should the text include:
- The blank lines around it?
- Any section headings that might appear between rules (like `## **Who approves a claim**`)?

**Options:**
- A) Strip leading/trailing whitespace from each rule's text
- B) Keep whitespace exactly as it appears between headings
- C) Include section headings in the previous rule's text
- D) Other (please describe)

**Recommended:** A — Strip leading/trailing whitespace so each rule's text is clean and consistent.

**Reason:** Clean text makes embeddings more accurate and matches how the tests check for content.

[Answer]: A

---

## Question 2: Score calculation edge cases

The score is `1 - cosine_distance`, kept between 0 and 1. If Chroma returns a negative distance (which shouldn't happen with cosine, but just to be safe) or a distance greater than 1, should we:

**Options:**
- A) Clamp the score to [0, 1] using `max(0, min(1, score))`
- B) Raise an error if distance is outside [0, 1]
- C) Trust Chroma completely and don't validate
- D) Other (please describe)

**Recommended:** A — Clamp to [0, 1] for safety, ensuring scores are always valid percentages.

**Reason:** Defensive programming prevents unexpected values from breaking the UI or citations logic.

[Answer]: A 

---

## Question 3: Rule ID matching in reply text

When finding rule IDs the reply mentions, should we:
- Match case-sensitively (only `FIN-001`, not `fin-001`)?
- Match rule IDs that appear in any context, including inside words like `CONFIN-001FUSION`?

**Options:**
- A) Case-sensitive, word-boundary only (the given `RULE_ID` regex uses `\b` word boundaries)
- B) Case-insensitive, word-boundary only
- C) Case-sensitive, anywhere in text (no word boundary check)
- D) Other (please describe)

**Recommended:** A — Use the given `RULE_ID` regex pattern with word boundaries, which is case-sensitive and matches IDs like `FIN-001` as separate tokens.

**Reason:** Matches the existing pattern in the code and ensures we only catch actual rule references.

[Answer]: A 

---

## Question 4: Ordering of found rule IDs

The requirement says "in the order the reply first names them." If a reply says:
> "Per FIN-003 and FIN-001, your meal limit is ₹2,500 (FIN-001)."

Should `found_rule_ids()` return:

**Options:**
- A) `["FIN-003", "FIN-001"]` — First mention order, no duplicates
- B) `["FIN-003", "FIN-001", "FIN-001"]` — All mentions in order
- C) `["FIN-001", "FIN-003"]` — Sorted alphabetically
- D) Other (please describe)

**Recommended:** A — First mention order with no duplicates, so each rule appears once in citation order.

**Reason:** Clean citation list that matches how humans read the reply, and the test expects no duplicates.

[Answer]: A

---

## Question 5: Empty search results

If the handbook index doesn't exist or a search returns zero passages (unlikely but possible), should `search()`:

**Options:**
- A) Return an empty list `[]`
- B) Raise an exception
- C) Return a list with a default "no results" passage
- D) Other (please describe)

**Recommended:** A — Return an empty list, letting the caller (handler.py) decide how to handle it.

**Reason:** The handler already checks for empty passages and falls back to asking Gemini without handbook context.

[Answer]: A 

---

## Question 6: Number of passages returned

The constant `TOP_K = 5` means we return up to 5 passages. If there are fewer than 5 rules in the index (not the case with our 12 rules, but for future-proofing), should we:

**Options:**
- A) Return all available rules, even if fewer than TOP_K
- B) Pad with empty passages to always return exactly TOP_K items
- C) Raise an error if fewer than TOP_K exist
- D) Other (please describe)

**Recommended:** A — Return all available results up to TOP_K, without padding or errors.

**Reason:** Chroma naturally returns up to n_results requested, and returning fewer is clearer than padding.

[Answer]: A 

---

## Assumptions I'm making:

1. **The handbook format is stable:** Each rule has exactly one heading matching `### **RULE-ID Title**` and the cleaned markdown removes the bold markers, leaving `### RULE-ID Title`.

2. **Chroma collection exists when searching:** The `open_collection()` function will raise `FileNotFoundError` if the index is missing, which the handler catches.

3. **Embeddings are consistent:** The same embedding model (`gemini-embedding-2`) is used for both indexing (RETRIEVAL_DOCUMENT) and querying (RETRIEVAL_QUERY), ensuring cosine similarity makes sense.

4. **Rule IDs are unique:** Each rule has a unique ID, so we don't need to worry about duplicate IDs in the handbook.

5. **The full_content format is fixed:** It's always `"{rule_id} {title}\n\n{text}"` as shown in the docstring and test.

Please review these assumptions. If any are wrong or need adjustment, let me know in your answer.

---

**Next step:** After you answer these questions, I'll write the requirements.md document and wait for your approval before moving to the execution plan.
