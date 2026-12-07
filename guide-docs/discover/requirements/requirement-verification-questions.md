# Module 5: Requirements Verification Questions

## Questions for the Student

### 1. Token format and signature algorithm
**Question:** The token format is `claim_id.decision.expiry.signature`. Should the signature be computed over the string with dots exactly as shown, or should each part be signed separately?

**Options:**
- A. Sign the concatenated string "claim_id.decision.expiry" with dots included
- B. Sign each part separately and concatenate the signatures
- C. Sign the parts with a different separator
- D. Other (please describe)

**Recommended:** A — The docstring and test show the signature covers "the first three parts joined by dots", so we sign the exact string "EXP-0035.approve.1795755245".

**Why:** This matches the test `sign("EXP-0035.approve.1800172800", KEY)` and the token structure described in the docstrings.

[Answer]: A

---

### 2. Claim ID format validation
**Question:** Should `check_token()` validate that the claim_id part matches the pattern `EXP-\d+`, or should it accept any claim_id string as long as the token has the right structure?

**Options:**
- A. Validate that claim_id matches the pattern EXP-\d+ (e.g., EXP-0035)
- B. Accept any non-empty string as a claim_id
- C. Only check that the token has four dot-separated parts
- D. Other (please describe)

**Recommended:** A — The test shows `EXP-0035` as the format, and the locked test file uses this pattern. The docstring says "claim IDs look like EXP-0035".

**Why:** The docstring explicitly states "claim IDs look like EXP-0035" and all test examples use this format.

[Answer]: A

---

### 3. Expiry boundary condition
**Question:** When `now` equals `expires_at` exactly, should the token be considered expired or still valid?

**Options:**
- A. Expired (now >= expires_at means expired)
- B. Still valid (now > expires_at means expired)
- C. Let the caller decide with a parameter
- D. Other (please describe)

**Recommended:** A — The test `test_an_expired_link_is_refused()` shows that when `now == expires_at`, the outcome should be "expired".

**Why:** The test explicitly checks `check_token(make_token("EXP-0035", "reject", NOW, KEY), KEY, NOW)[0] == "expired"`, showing that equality means expired.

[Answer]: A

---

### 4. Decision validation
**Question:** Should `check_token()` validate that the decision is exactly "approve" or "reject", or should it accept any string?

**Options:**
- A. Only accept "approve" or "reject" as valid decisions
- B. Accept any non-empty string
- C. Accept approve, reject, and other values defined elsewhere
- D. Other (please describe)

**Recommended:** A — The docstring says "the decision is approve or reject", and the locked tests only use these two values.

**Why:** The docstring explicitly states the decision must be "approve or reject", and both `approvals.py` and the tests only use these two values.

[Answer]: A

---

### 5. Database transaction handling in record_decision()
**Question:** Since `record_decision()` should not commit, should it start a transaction if one isn't already active, or should it assume the caller has already started one?

**Options:**
- A. Assume the caller has started a transaction; just execute the UPDATE
- B. Start a transaction if one isn't active, but don't commit
- C. Check for an active transaction and raise an error if none exists
- D. Other (please describe)

**Recommended:** A — The docstring says "approvals.py runs this inside its own transaction", and the test creates a simple in-memory database connection without explicit transaction setup.

**Why:** The rule states "record_decision() doesn't commit; approvals.py runs it inside its own transaction", indicating the caller manages transactions.

[Answer]: A

---

### 6. Error handling for malformed tokens
**Question:** If a token has fewer or more than 4 parts (not exactly 3 dots), what should `check_token()` return?

**Options:**
- A. ("invalid", "", "")
- B. Raise an exception
- C. ("invalid", claim_id, decision) with whatever parts were found
- D. Other (please describe)

**Recommended:** A — The test `test_a_badly_formed_token_is_refused()` shows that malformed tokens should return `("invalid", "", "")`.

**Why:** The docstring states "For 'invalid', return '' for claim_id and decision", and the test confirms this behavior.

[Answer]: A

---

## Assumptions

1. **HMAC encoding:** The payload for signing is encoded as UTF-8 bytes before being passed to the HMAC function.

2. **Signature format:** The signature is always lowercase hexadecimal (64 characters, using 0-9 and a-f only).

3. **Thread safety:** While `record_decision()` uses a guarded UPDATE to handle concurrent clicks, we rely on SQLite's transaction isolation to prevent race conditions.

4. **Key length:** The secret key is always exactly 32 bytes (as created by `approvals.py` using `secrets.token_bytes(32)`).

5. **No logging in links.py:** Since the module rules say to never print, log or commit the key, and `links.py` should be pure logic, we won't add any logging to these functions.

6. **Decision values in record_decision():** The `new_status` parameter will be "approved" or "rejected" (not "approve" or "reject"), as this is what `approvals.py` passes based on its `DECISIONS` mapping.

