# Requirements Verification Questions - Module 1

## Question 1: Empty Response Handling
When Gemini returns a response with no text (empty answer), what should `call_gemini()` return for the "reply" field?

**Options:**
- A. Return an empty string `""`
- B. Return a message like "No response from Gemini"
- C. Raise a `GeminiAPIError` exception
- D. Other (please describe)

**Recommended:** A - Return an empty string `""`

**Why:** The docstring says `"" if there is none`, so an empty reply is valid and not an error. The handler can decide how to show it to the user.

[Answer]: A

---

## Question 2: Retry Behavior - What Errors to Retry
Should the retry logic catch all exceptions, or only specific ones (like network errors, 503 Service Unavailable)?

**Options:**
- A. Retry all exceptions during the API call
- B. Only retry specific network/service errors (like 503, timeout)
- C. Only retry exceptions with "503" or "overloaded" in their message
- D. Other (please describe)

**Recommended:** A - Retry all exceptions during the API call

**Why:** The test shows `RuntimeError("503 The model is overloaded")` being retried, and the module is for a learning context. Retrying all exceptions is simpler and more reliable than trying to identify specific error types.

[Answer]: A

---

## Question 3: Duration Measurement
Should the "duration" field include only the successful call's time, or the total time including all retry attempts and waits?

**Options:**
- A. Only the successful call's time
- B. Total time including all retries and waits
- C. Only the API call time, excluding tenacity's wait time
- D. Other (please describe)

**Recommended:** B - Total time including all retries and waits

**Why:** The function returns "the seconds the call took, including any retries" (from the docstring). This gives the user a true picture of how long they waited.

[Answer]: B

---

## Question 4: GeminiAPIError Message
When all 3 retry attempts fail, what message should the `GeminiAPIError` contain?

**Options:**
- A. A generic message like "Gemini API call failed after 3 attempts"
- B. Include the last exception's details in the message
- C. Just "API Error" (keep it very short)
- D. Other (please describe)

**Recommended:** A - A generic message like "Gemini API call failed after 3 attempts"

**Why:** The requirement says "raise GeminiAPIError with a short message." A generic message is clear and doesn't expose internal error details to the employee. The handler converts it to a friendly message anyway.

[Answer]: A

---

## Assumptions

1. **API Key Validity:** We assume the API key in `.env` is valid when present. We don't validate its format or test it separately.

2. **Response Structure:** We assume Gemini responses always have a `.text` attribute and a `.usage_metadata` attribute with the three token count fields (`prompt_token_count`, `candidates_token_count`, `total_token_count`).

3. **Thread Safety:** This is a single-threaded application (one message at a time), so we don't need locks or thread-safe retry logic.

4. **LangSmith Integration:** We assume the `@traceable` decorator will automatically capture the dict we return as long as it has a "usage_metadata" key with the structure LangSmith expects.

5. **Logging:** We'll log retry attempts using the existing logger to help with debugging, but won't add extensive logging since the existing code is minimal.

6. **Wait Times:** Using tenacity's `wait_exponential(multiplier=1, min=1, max=4)` means: wait 1 second before retry #2, then 2 seconds before retry #3 (exponential growth, capped at 4 seconds).
