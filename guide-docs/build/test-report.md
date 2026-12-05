# Module 2: Test Report

## Unit Tests

**Command:** `uv run pytest tests/test_module2.py -v`

**Result:** ✅ All tests passed

```
tests\test_module2.py ...... s
======================== 6 passed, 1 skipped in 4.80s =========================
```

**Details:**
- ✅ `test_the_handbook_splits_into_its_12_rules` - PASSED
- ✅ `test_each_rule_has_its_id_title_and_text` - PASSED
- ✅ `test_the_closest_rule_comes_first` - PASSED
- ✅ `test_passages_are_best_first_with_all_their_fields` - PASSED
- ✅ `test_only_rule_ids_the_search_found_are_kept` - PASSED
- ✅ `test_a_made_up_rule_is_never_shown_as_a_source` - PASSED
- ⏭️ `test_live_the_meal_question_finds_fin_001` - SKIPPED (live test, requires RUN_LIVE=1)

---

## Index Building

**Command:** `uv run build_index.py`

**Result:** ✅ Success - 12 rules indexed

**Output (last lines):**
```
✓ Index building complete!
  - Handbook: handbook\finance-policy.md
  - Index: chroma_data/
  - Rules indexed: 12
```

---

## Integration Test 1: Meal Limit Question

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:** ✅ FIN-001 cited correctly

**Citations returned:** Only FIN-001 (which the reply mentions)

**Reply excerpt:** "Your meal limit depends on your grade... Grade 1: ₹1,500 (FIN-001)... Grade 2: ₹2,000 (FIN-001)... Grade 3: ₹2,500 (FIN-001)"

**Confidence:** "verified" with score 0.72

---

## Integration Test 2: Non-existent Rule FIN-099

**Command:** `uv run ask.py "What does rule FIN-099 say?" --as E012`

**Result:** ✅ No citation for FIN-099

**Citations returned:** None (the "citations" key is absent from response)

**Reply:** "The provided handbook passages do not cover rule FIN-099. Please ask the Finance team."

**Confidence:** "unsure" with note "The answer cites no handbook rule."

---

## Code Quality Check

**Command:** `uv run check.py`

**Result:** ✅ 8/8 checks passed

**Output:**
```
Results: 8/8 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

**All checks:**
- ✅ All .env settings have values
- ✅ GET / returns the chat page
- ✅ GET /api/employees returns staff list
- ✅ POST /api/chat returns reply, steps, usage
- ✅ Gemini answers test question
- ✅ LangSmith tracing is configured
- ✅ handle() returns a reply
- ✅ Handbook index exists

---

## Files Modified

Only the three required functions were implemented:

1. **build_index.py** - `split_into_rules()` function (38 lines added)
2. **handbook_search.py** - `search()` function (44 lines added)
3. **handbook_search.py** - `found_rule_ids()` function (17 lines added)

**No other application files were modified.** All given code (download, embedding, handler.py, main.py, UI, tests) remains unchanged.

---

## Summary

All requirements met:
- ✅ Handbook splits into 12 rules with correct content boundaries
- ✅ Search returns closest passages by semantic similarity with scores 0-1
- ✅ Citations filter out made-up rule IDs (like FIN-099)
- ✅ All unit tests pass
- ✅ Index builds successfully
- ✅ Integration tests confirm correct behavior
- ✅ Code quality checks pass
