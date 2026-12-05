# Requirements: Module 1 - Gemini API Call

## Goal

Implement the `call_gemini(message_text, system_instruction)` function that reliably calls Google's Gemini API, automatically retries on failures, and returns the response text with accurate token usage counts for cost tracking.

## Functional Requirements

### FR1: Make the API Call
Call Gemini using the Google GenAI SDK with:
- API key from environment variable `GEMINI_API_KEY`
- Model name from the constant `MODEL_NAME`
- User's message as `contents`
- System instruction passed through `GenerateContentConfig`

**Test:** `test_it_sends_the_question_and_the_instruction` verifies the correct API call structure.

### FR2: Return the Response Text
Extract the text from Gemini's response and return it in the "reply" field. If the response has no text, return an empty string `""`.

**Test:** `test_it_returns_the_answer` checks that the reply text is correctly extracted.

### FR3: Return Real Token Counts
Read three token counts from the response's `usage_metadata`:
- `prompt_token_count` → returned as `input_tokens`
- `candidates_token_count` → returned as `output_tokens`
- `total_token_count` → returned as `total_tokens`

Never estimate or calculate these values. LangSmith uses these exact numbers to calculate costs.

**Test:** `test_it_returns_the_real_token_counts` verifies the token counts are read from the response, not invented.

### FR4: Retry on Failure
If the API call fails (any exception), retry it automatically:
- Maximum 3 attempts total (not 3 retries after the first attempt)
- Wait time increases between attempts: 1 second before attempt 2, 2 seconds before attempt 3
- If all 3 attempts fail, raise `GeminiAPIError` with the message "Gemini API call failed after 3 attempts"

**Tests:** 
- `test_a_failure_is_retried` checks that one failure leads to a retry that succeeds
- `test_it_gives_up_after_three_attempts` verifies exactly 3 attempts are made before giving up

### FR5: Measure Total Duration
Return the total time taken (in seconds) for the entire function call, including all retry attempts and wait times between them.

**Test:** `test_it_reports_how_long_the_call_took` checks that a duration value is returned.

### FR6: Return Structure
Return a dictionary with three keys:
```python
{
    "reply": str,  # The response text, or "" if none
    "usage_metadata": {
        "input_tokens": int,
        "output_tokens": int,
        "total_tokens": int
    },
    "duration": float  # Seconds, including retries
}
```

**Test:** All tests rely on this structure.

## Guardrails

### G1: API Key Security
The API key must never be printed, logged, or written to any file. It is read only from the `.env` file through `os.getenv()`.

**Enforcement:** Code review. The key is only passed to `genai.Client()` and never exposed elsewhere.

**Test:** Manual inspection and the final key-check command on staged files.

### G2: Preserve Existing Code
The following must not be changed:
- The `@traceable` decorator line above `call_gemini()`
- Library versions in `pyproject.toml`
- Any file outside `gemini_client.py` (except optional new test files)
- The locked test file `tests/test_module1.py`

**Enforcement:** Code review and execution plan checklist.

**Test:** File comparison or git diff.

### G3: Use Exact Library Versions
Use the library versions specified in `pyproject.toml` without modification. If a version seems wrong, check PyPI first rather than changing it.

**Enforcement:** No changes to `pyproject.toml`.

**Test:** Execution plan checklist.

## Testing Strategy

### Unit Tests (Automated)
Run `uv run pytest tests/test_module1.py`:
- 6 tests with a fake Gemini client (no API key needed)
- 1 live test (skipped unless `RUN_LIVE=1`)
- Tests cover: response extraction, token counts, retry logic, error handling, duration measurement

### Integration Test (Manual)
Run `uv run ask.py "What is FinnacleDesk?" --as E012`:
- Calls the real Gemini API with a real key
- Prints the response and token usage
- Verifies end-to-end flow through `handler.py`

### Code Quality Check (Automated)
Run `uv run check.py`:
- Validates code structure and adherence to requirements
- All checks must pass

### Security Check (Manual)
Before commit, run:
```bash
git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"
```
- Must find no API keys in staged files
- Empty output (or grep error) is success
