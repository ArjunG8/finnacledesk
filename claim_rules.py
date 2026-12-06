"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def _normalize_vendor(vendor: str) -> str:
    """Normalize vendor name: uppercase and collapse multiple spaces to single space."""
    import re
    normalized = vendor.upper()
    normalized = re.sub(r'\s+', ' ', normalized)
    return normalized.strip()


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    # Step 2: Build duplicate detection set
    earlier_set = set()
    for earlier in earlier_claims:
        normalized_vendor = _normalize_vendor(earlier["vendor"])
        earlier_date = date.fromisoformat(earlier["expense_date"])
        earlier_set.add((normalized_vendor, earlier_date))
    
    # Step 3: FIN-001 meal limit check
    grade = claim["grade"]
    amount = claim["amount"]
    meal_limits = rules["meal_limit"]
    
    if grade and grade in meal_limits:
        limit = meal_limits[grade]
        fin001_passed = amount <= limit
        fin001_checked = f"amount ₹{amount:,.2f} against grade {grade} limit ₹{limit:,.2f}"
    else:
        fin001_passed = False
        fin001_checked = f"grade '{grade}' has no known meal limit"
    
    # Step 4: FIN-003 deadline check
    expense_date = date.fromisoformat(claim["expense_date"])
    age_days = (today - expense_date).days
    max_age = rules["max_age_days"]
    fin003_passed = age_days <= max_age
    fin003_checked = f"expense date {expense_date} is {age_days} days old, limit is {max_age} days"
    
    # Step 5: FIN-008 duplicate check
    current_vendor_normalized = _normalize_vendor(claim["vendor"])
    current_pair = (current_vendor_normalized, expense_date)
    is_duplicate = current_pair in earlier_set
    fin008_passed = not is_duplicate
    if is_duplicate:
        fin008_checked = f"found matching earlier claim: vendor '{current_vendor_normalized}' on {expense_date}"
    else:
        fin008_checked = f"no earlier claim for vendor '{current_vendor_normalized}' on {expense_date}"
    
    # Step 6: Build checks list
    checks = [
        {"rule_id": "FIN-001", "name": "Meal limit", "checked": fin001_checked, "passed": fin001_passed},
        {"rule_id": "FIN-003", "name": "Deadline", "checked": fin003_checked, "passed": fin003_passed},
        {"rule_id": "FIN-008", "name": "Duplicate", "checked": fin008_checked, "passed": fin008_passed},
    ]
    
    # Step 7: Determine decision and decided_by based on priority
    if not fin008_passed:
        decision = "refused"
        decided_by = "FIN-008"
    elif not fin003_passed:
        decision = "refused"
        decided_by = "FIN-003"
    elif not fin001_passed:
        decision = "manager_review"
        decided_by = ""
    else:
        decision = "approved"
        decided_by = "AUTO-001"
    
    # Step 8: Return result
    return {"decision": decision, "decided_by": decided_by, "checks": checks}
