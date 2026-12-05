# Code Generation Plan: Module 1 - Gemini API Call

## Implementation Steps

### Step 1: Add the Retry Decorator
- [x] Add `@retry` decorator above the existing `@traceable` decorator
- [x] Configure it with `stop=stop_after_attempt(3)` - maximum 3 attempts total
- [x] Configure it with `wait=wait_exponential(multiplier=1, min=1, max=4)` - exponential backoff
- [x] This decorator will automatically retry the function on any exception

**Why this order:** The decorator needs to be above `@traceable` so it wraps the entire traced call.

### Step 2: Set Up Duration Tracking
- [x] At the start of the function body, capture `start_time = time.time()`
- [x] This will be used at the end to calculate total duration including retries

**Why this matters:** We need to measure the total time the user waits, including all retry delays.

### Step 3: Create the Gemini Client
- [x] Create the client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] This reads the API key from the environment (loaded from `.env` by the existing `load_dotenv()`)

**Why this approach:** The `genai.Client` is the entry point for the Google GenAI SDK. We pass the key once here.

### Step 4: Build the Configuration Object
- [x] Create the config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] This packages the system instruction that tells Gemini how to behave (like "Be brief")

**Why separate config:** The API requires a `GenerateContentConfig` object, not a plain string.

### Step 5: Make the API Call
- [x] Call Gemini: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- [x] This sends the user's question to Gemini with the system instruction
- [x] If this fails, the retry decorator will automatically try again

**Why this structure:** This matches the Google GenAI SDK's API and passes all required parameters.

### Step 6: Extract the Response Text
- [x] Get the reply text: `reply_text = response.text if hasattr(response, "text") else ""`
- [x] This handles the case where Gemini returns no text (returns empty string per FR2)

**Why check hasattr:** Some responses might not have a `text` attribute if Gemini returns nothing.

### Step 7: Extract Token Counts
- [x] Read the usage metadata: `usage = response.usage_metadata`
- [x] Extract three counts:
  - `input_tokens = usage.prompt_token_count`
  - `output_tokens = usage.candidates_token_count`
  - `total_tokens = usage.total_token_count`

**Why these exact names:** Gemini returns `prompt_token_count`, `candidates_token_count`, and `total_token_count`. We must use the real values, never estimates.

### Step 8: Calculate Total Duration
- [x] Capture end time: `end_time = time.time()`
- [x] Calculate duration: `duration = end_time - start_time`
- [x] This includes the API call time plus any retry waits

**Why subtract:** This gives us the total elapsed seconds as a float.

### Step 9: Assemble the Return Dictionary
- [x] Build the return dict with three keys:
  ```python
  return {
      "reply": reply_text,
      "usage_metadata": {
          "input_tokens": input_tokens,
          "output_tokens": output_tokens,
          "total_tokens": total_tokens
      },
      "duration": duration
  }
  ```

**Why this structure:** This matches what `handler.py` expects and what LangSmith's `@traceable` decorator will record.

### Step 10: Add Error Handling (Optional Explicit Handling)
- [x] The `@retry` decorator automatically handles retries
- [x] After 3 failed attempts, tenacity raises the last exception
- [x] We need to catch this and raise `GeminiAPIError` instead
- [x] Wrap the main logic in try/except:
  ```python
  try:
      # Steps 3-9 go here
  except Exception as e:
      raise GeminiAPIError("Gemini API call failed after 3 attempts") from e
  ```

**Why wrap it:** The retry decorator will re-raise the last exception after 3 attempts. We catch it and convert it to our custom `GeminiAPIError` that the handler expects.

## Code Structure

The final function will look like:
```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))
@traceable(run_type="llm", name="gemini_call",
           metadata={"ls_provider": "google_genai", "ls_model_name": MODEL_NAME})
def call_gemini(message_text: str, system_instruction: str) -> dict:
    """...(existing docstring)..."""
    start_time = time.time()
    
    try:
        # Create client
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        
        # Build config
        config = types.GenerateContentConfig(system_instruction=system_instruction)
        
        # Make API call
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=message_text,
            config=config
        )
        
        # Extract text
        reply_text = response.text if hasattr(response, "text") else ""
        
        # Extract token counts
        usage = response.usage_metadata
        input_tokens = usage.prompt_token_count
        output_tokens = usage.candidates_token_count
        total_tokens = usage.total_token_count
        
        # Calculate duration
        duration = time.time() - start_time
        
        # Return result
        return {
            "reply": reply_text,
            "usage_metadata": {
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": total_tokens
            },
            "duration": duration
        }
    except Exception as e:
        raise GeminiAPIError("Gemini API call failed after 3 attempts") from e
```

## Verification After Each Step

After implementing:
1. Check syntax - no Python errors
2. Verify imports are still at the top
3. Verify `@traceable` line unchanged
4. Run `uv run pytest tests/test_module1.py` to test behavior
5. Run `uv run ask.py "test" --as E012` to test with real API
6. Run `uv run check.py` to verify code quality

## Notes

- **All imports already exist** at the top of the file (no new imports needed)
- **The docstring stays** exactly as written
- **The function signature stays** exactly as written
- **The `@traceable` decorator stays** on its own line, unchanged
- **No logging added** unless tests fail and we need to debug
