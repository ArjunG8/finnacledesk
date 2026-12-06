"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012 or E0123 (3 or 4 digits); people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Match E followed by 3 or 4 digits, case-insensitive
    pattern = r'\bE\d{3,4}\b'
    found_ids = re.findall(pattern, text, re.IGNORECASE)
    
    # Convert to uppercase for comparison
    asker_id_upper = asker_id.upper()
    
    for found_id in found_ids:
        if found_id.upper() != asker_id_upper:
            return {
                "title": "Access restricted",
                "reason": f"You can only view your own information. Questions about other employees' data (like {found_id.upper()}) are not allowed."
            }
    
    return None

