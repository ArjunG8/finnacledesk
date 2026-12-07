# Module 5: Execution Plan

## Files to Change

### 1. `links.py` (modify)
Fill in the four empty functions:
- `sign()` - compute HMAC-SHA256 signature
- `make_token()` - create signed token
- `check_token()` - validate token structure, signature, and expiry
- `record_decision()` - atomic database update for first-click-wins

**Order:** Implement in this sequence since each builds on the previous:
1. First `sign()` - the foundation for signatures
2. Then `make_token()` - uses `sign()`
3. Then `check_token()` - validates what `make_token()` creates, uses `sign()`
4. Finally `record_decision()` - independent database logic

## Tests to Run

### Module 5 tests
Run `uv run pytest tests/test_module5.py` to verify:
- Signature computation with HMAC-SHA256
- Token generation with correct format
- Token validation (structure, signature, expiry)
- Race-free decision recording

### Full test suite
Run `uv run pytest` to ensure no regressions in earlier modules.

### Manual terminal tests
1. `uv run approvals.py list` - view waiting claims with links
2. `uv run approvals.py decide "<approve_link>"` - record first decision
3. Run same command again - verify it reports "already recorded"

### Code quality check
Run `uv run check.py` to verify code style and safety.

### Chat page route test
Test through `POST /api/chat` to ensure end-to-end flow still works.

### Key safety check
Before commit: `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` must find nothing.

## What We Will Not Do

- Modify any given files (`approvals.py`, `approval_pages.py`, locked `tests/test_module5.py`)
- Change database schema or add new tables
- Add logging to `links.py` (kept pure, no side effects)
- Start or commit database transactions in `record_decision()`
- Generate or store the secret key (handled by `approvals.py`)
- Modify link expiry logic or timestamp handling
- Create web pages or HTTP endpoints
- Add additional validation beyond requirements (e.g., checking if claim exists)

## Implementation Notes

**Security focus:** The two critical security properties are:
1. Timing-safe comparison with `hmac.compare_digest()` prevents attackers from learning signature bytes through timing measurements
2. Atomic UPDATE with `WHERE status = 'manager_review'` prevents race conditions where two simultaneous clicks both record decisions

**Why one UPDATE matters:** Reading the status first, then writing, would have a race condition: Thread A reads "manager_review", Thread B reads "manager_review", A writes "approved", B writes "rejected" - both succeed. The WHERE clause ensures only one write can match.
