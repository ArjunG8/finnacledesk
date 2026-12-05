# Execution Plan: Module 1 - Gemini API Call

## Overview
Implement the `call_gemini()` function body in `gemini_client.py`. This is a single unit of work that adds retry logic, API calling, and response processing to the existing function skeleton.

## Files to Change

### 1. `gemini_client.py` (modify)
**What changes:** Fill in the body of `call_gemini(message_text, system_instruction)` function.

**What stays the same:**
- All imports at the top
- The `MODEL_NAME` constant
- The `GeminiAPIError` class
- The `@traceable` decorator line above the function
- The function signature and docstring

**What gets added:**
- Retry decorator from tenacity
- Duration tracking with `time.time()`
- Gemini client creation with API key
- API call with proper configuration
- Response text extraction
- Token count extraction from `usage_metadata`
- Error handling with `GeminiAPIError`
- Return dictionary assembly

**Lines of code:** Approximately 15-20 lines inside the function body.

## Tests to Run

### 1. Unit Tests
```bash
uv run pytest tests/test_module1.py
```
**Expected result:** All 6 non-live tests pass. The live test is skipped (no `RUN_LIVE=1`).

### 2. Integration Test
```bash
uv run ask.py "What is FinnacleDesk?" --as E012
```
**Expected result:** Prints a response from Gemini with token counts (input_tokens, output_tokens, total_tokens) all greater than 0.

### 3. Code Quality Check
```bash
uv run check.py
```
**Expected result:** All checks pass (every line shows PASS).

## What We Will NOT Do

1. **No changes to other files:** We will not modify `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, or any test files.

2. **No changes to locked tests:** `tests/test_module1.py` is locked and will not be modified.

3. **No new dependencies:** All required libraries (`google-genai`, `tenacity`, `langsmith`, etc.) are already in `pyproject.toml`.

4. **No logging additions:** We will use the existing `logger` instance if needed, but won't add extensive logging since the existing code is minimal.

5. **No configuration files:** We won't add or modify any config files. The `.env` file already contains the API key.

6. **No optimization beyond requirements:** We'll implement exactly what's needed - no caching, no batching, no advanced error classification.

## Implementation Order

1. Add the retry decorator to the function
2. Add duration tracking (start time)
3. Create the Gemini client with API key
4. Make the API call with the correct configuration
5. Extract the response text (handle empty text case)
6. Extract token counts from usage_metadata
7. Calculate duration (end time - start time)
8. Assemble and return the result dictionary
9. Handle the case where all retries fail (raise GeminiAPIError)

## Verification Steps

After implementation:
1. Run the unit tests - all must pass
2. Run the integration test - must show real token counts
3. Run the code quality check - all must pass
4. Verify no changes were made to other files
5. Verify the `@traceable` decorator is still in place

## Estimated Effort
- Implementation: 10-15 minutes
- Testing and verification: 5-10 minutes
- Total: ~20-25 minutes
