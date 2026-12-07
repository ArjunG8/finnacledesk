# Module 5: Code Generation Plan

## Step 1: Implement sign() function
- [x] Import `hmac` and `hashlib` modules at top of `links.py`
- [x] Encode the payload string as UTF-8 bytes
- [x] Create HMAC using `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Convert digest to hexadecimal using `.hexdigest()`
- [x] Return the 64-character hex string
- [x] Verify: runs without error, returns lowercase hex string

## Step 2: Implement make_token() function
- [x] Build the payload by joining claim_id, decision, and expires_at with dots
- [x] Convert expires_at (int) to string for the payload
- [x] Call `sign()` with the payload and key
- [x] Return the token as `payload.signature`
- [x] Verify: returns string with exactly 3 dots

## Step 3: Implement check_token() function
- [x] Import `re` module for pattern matching
- [x] Split token by dots to get 4 parts; if not exactly 4, return `("invalid", "", "")`
- [x] Extract claim_id, decision, expiry_str, signature from parts
- [x] Validate claim_id matches pattern `^EXP-\d+$`
- [x] Validate decision is exactly "approve" or "reject"
- [x] Validate expiry_str is 1-12 digits using pattern `^\d{1,12}$`
- [x] Validate signature is exactly 64 hex characters using pattern `^[0-9a-f]{64}$`
- [x] If any validation fails, return `("invalid", "", "")`
- [x] Convert expiry_str to int
- [x] Check if `now >= expires_at`; if true, return `("expired", claim_id, decision)`
- [x] Recompute signature by calling `sign(f"{claim_id}.{decision}.{expiry_str}", key)`
- [x] Compare signatures using `hmac.compare_digest(computed, signature)`
- [x] If signatures don't match, return `("invalid", "", "")`
- [x] If all checks pass, return `("ok", claim_id, decision)`
- [x] Verify: handles all test cases correctly

## Step 4: Implement record_decision() function
- [x] Execute UPDATE query: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- [x] Pass parameters: `(new_status, claim_id)`
- [x] Get the cursor from execute
- [x] Check `cursor.rowcount` to see how many rows were updated
- [x] Return `True` if rowcount is 1, `False` otherwise
- [x] Verify: does not call `commit()`, only executes UPDATE

## Step 5: Run tests and verify
- [x] Run `uv run pytest tests/test_module5.py` - all tests pass
- [x] Run `uv run pytest` - all tests including earlier modules pass
- [x] Run `uv run check.py` - all checks pass
- [x] Verify no print statements or logging added
- [x] Verify `hmac.compare_digest()` is used, not `==`
- [x] Verify record_decision() uses single guarded UPDATE

## Step 6: Manual testing
- [x] Run `uv run approvals.py list` - shows waiting claim with links
- [x] Copy an Approve link
- [x] Run `uv run approvals.py decide "<link>"` - prints "Decision recorded: approved"
- [x] Run same command again - prints "Decision already recorded"
- [x] Test chat page route with `POST /api/chat`

## Step 7: Final verification
- [x] Review code matches all requirements and guardrails
- [x] No timing-attack vulnerabilities (using `hmac.compare_digest`)
- [x] No race conditions (single UPDATE with WHERE clause)
- [x] No key exposure (no print/log statements)
- [x] No transaction commits in `record_decision()`

## Code Style Notes

- Keep functions simple and focused on one task
- Use descriptive variable names (e.g., `payload`, `computed_signature`, `provided_signature`)
- Add inline comments only where the security reasoning matters (e.g., "timing-safe comparison")
- Match the existing code style in the project
- No type hints needed (project doesn't use them)
