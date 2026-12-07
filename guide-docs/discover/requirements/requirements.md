# Module 5: Requirements

## Goal

Implement four functions in `links.py` that enable secure manager approval links with two guarantees: links cannot be forged or altered, and only the first click records a decision.

## Functional Requirements

### FR1: Create HMAC-SHA256 signatures
The `sign()` function computes an HMAC-SHA256 signature over a payload string using a secret key. The signature is returned as 64 lowercase hexadecimal characters. The payload is encoded as UTF-8 before signing.

**Test:** `sign("EXP-0035.approve.1800172800", KEY)` returns `"c4cc7040613084bd8ff103de8d4a19e38484fc1427fd9ca78c7308e21764bf9c"`. Different payloads or keys produce different signatures.

### FR2: Generate signed tokens
The `make_token()` function creates a token in the format `claim_id.decision.expires_at.signature`. The signature is computed by calling `sign()` on the first three parts joined with dots (e.g., `"EXP-0035.approve.1795755245"`).

**Test:** `make_token("EXP-0035", "approve", LATER, KEY)` returns a string starting with `"EXP-0035.approve."` and containing exactly 3 dots.

### FR3: Validate token structure and signature
The `check_token()` function validates a token and returns `(outcome, claim_id, decision)`. It checks:
- Structure: exactly 4 dot-separated parts
- Claim ID format: matches pattern `EXP-\d+`
- Decision: exactly "approve" or "reject"
- Expiry: 1-12 digits
- Signature: exactly 64 hexadecimal characters
- Signature verification: recomputes the signature and compares using `hmac.compare_digest()`

The outcome is `"invalid"` if structure or signature is wrong, `"expired"` if `now >= expires_at`, or `"ok"` otherwise. For invalid tokens, claim_id and decision are empty strings.

**Test:** A good token returns `("ok", "EXP-0035", "approve")`. Changing any character, using the wrong key, or malformed tokens return `("invalid", "", "")`. A token where `now >= expires_at` returns `("expired", "EXP-0035", "approve")`.

### FR4: Record the first decision atomically
The `record_decision()` function updates the database only if the claim is still waiting. It executes one UPDATE statement: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`. The function returns `True` if one row was updated (first click), or `False` if zero rows were updated (already decided). It does not commit.

**Test:** First call to `record_decision(conn, "EXP-0035", "approved")` returns `True` and sets status to "approved" with decided_by "manager". A second call with any status returns `False` and changes nothing. If the claim's status is not "manager_review", the function returns `False`.

## Guardrails

### G1: Timing-safe signature comparison
Signatures are compared using `hmac.compare_digest()`, never with `==`. This prevents timing attacks where the comparison time could reveal how many characters of a forged signature matched.

**Code enforcement:** `check_token()` uses `hmac.compare_digest(computed_signature, provided_signature)`.

### G2: Race-condition-free decision recording
Only the first decision is recorded, even if two clicks arrive simultaneously. This is enforced by a single UPDATE with a WHERE clause that includes `status = 'manager_review'`. The row count determines whether this was the first click.

**Code enforcement:** `record_decision()` uses `UPDATE ... WHERE claim_id = ? AND status = 'manager_review'` and checks `cursor.rowcount`.

### G3: No key exposure
The secret key is never printed, logged, or committed to version control. Only `approvals.py` reads it from `data/approval.key` (which is in `.gitignore`). The `links.py` functions receive the key as a parameter and use it only for cryptographic operations.

**Code enforcement:** No `print()` or `logging` calls in `links.py`. The key is passed as a bytes parameter and not stored.

### G4: Transaction isolation
`record_decision()` does not commit the transaction. The caller (`approvals.py`) manages transaction boundaries, allowing it to roll back if needed or combine the update with other operations.

**Code enforcement:** `record_decision()` calls only `conn.execute()` and `cursor.rowcount`, never `conn.commit()`.

## Out of Scope

- Starting or managing database transactions (handled by `approvals.py`)
- Generating or storing the secret key (handled by `approvals.py`)
- Creating or managing link expiry timestamps (handled by `approvals.py`)
- Web page rendering or HTTP handling (handled by `approval_pages.py`)
- Logging decisions or errors (handled by `approvals.py`)
