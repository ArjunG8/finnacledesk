# Requirements Verification Questions

## Question 1: Duplicate detection timing
When comparing vendors for duplicates (FIN-008), should the normalization (removing extra spaces, converting to uppercase) happen once when building the set, or on every lookup?

A. Normalize once when building the set, store normalized (vendor, date) pairs  
B. Normalize on every lookup, keeping original vendor strings in the set  
C. Normalize both when building and when looking up  
**D. Normalize both: build a set of normalized pairs, then normalize the current claim's vendor for lookup (recommended—clearest and matches "build a set so each check is one lookup")**

Other (please describe):

[Answer]: D

---

## Question 2: Check order and early exit
When a claim fails multiple rules (for example both over limit and past deadline), should we:

A. Stop at the first failed rule and return immediately  
**B. Run all three checks and collect results, then decide based on priority (recommended—gives complete information for the checks list)**  
C. Only run checks until we have enough to make a decision

Other (please describe):

[Answer]: B

---

## Question 3: Date comparison for FIN-003
The rule says "at most max_age_days old" where "30 days passes, 31 fails". If today is 2026-12-09 and the expense is 2026-11-09, is that:

A. 30 days old (passes)—count the difference as today - expense_date  
**B. 30 days old (passes)—the expense is from 30 days ago (recommended—matches the test)**  
C. 31 days old (fails)—count inclusive

Other (please describe):

[Answer]: B

---

## Question 4: Empty or missing grade handling
If the grade is an empty string "" or not found in the meal_limit dictionary, should we:

**A. Treat both the same: return manager_review (recommended—matches "no known limit for the grade goes to the manager")**  
B. Distinguish between "" and None  
C. Raise an error

Other (please describe):

[Answer]: A

---

## Question 5: Vendor normalization details
When normalizing vendor names for duplicate detection, should we:

A. Only strip leading/trailing spaces  
B. Only convert to uppercase  
**C. Convert to uppercase AND collapse all consecutive spaces to single spaces, then strip (recommended—handles "Cafe  Aroma" matching "CAFE AROMA")**  
D. Remove all spaces entirely

Other (please describe):

[Answer]: C

---

## Question 6: Check result details
For the "checked" field in each check, what level of detail is appropriate?

A. Just the values compared, like "2501 vs 2500"  
**B. Descriptive text that explains what was compared, like "amount ₹2,501 against grade 3 limit ₹2,500" (recommended—clearer for audit trail)**  
C. Minimal text, like "amount check"

Other (please describe):

[Answer]: B

---

## Assumptions

1. **Date objects**: The `expense_date` in the claim dict is a string "YYYY-MM-DD" that needs to be parsed to a date object for comparison with `today` (which arrives as a date object).

2. **Earlier claims format**: Each item in `earlier_claims` has at least "vendor" (string) and "expense_date" (string "YYYY-MM-DD") fields.

3. **Numeric types**: The `amount` field is already a number (int or float), not a string.

4. **Rule priority**: When multiple rules fail, the order is FIN-008 (duplicate) > FIN-003 (deadline) > FIN-001 (meal limit), based on the test `test_a_duplicate_wins_over_the_deadline`.

5. **Return structure**: All three checks must always be in the checks list, in order [FIN-001, FIN-003, FIN-008], even when a rule fails and causes refusal.

6. **Grade as string**: The grade field is always a string (like "1", "2", "3", or ""), never an integer.
