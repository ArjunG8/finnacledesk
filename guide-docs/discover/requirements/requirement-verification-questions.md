# Module 3a: Requirements Verification Questions

Before writing the requirements, I need to clarify a few design choices and confirm my understanding.

---

## Question 1: CSV parsing approach
The expense claims and employee data are in CSV files. Should the tool:

**A.** Use Python's built-in `csv` module to read the files each time the tool is called  
**B.** Use pandas to read the files  
**C.** Load the data once at server startup and keep it in memory  
**D.** Other (please describe)

**Recommended:** A — Use the built-in `csv` module to read the files each time. This keeps dependencies minimal, matches the FastMCP pattern of stateless tools, and ensures fresh data on every call without needing a cache invalidation strategy.

**Why:** The dataset is small (6 claims), so performance isn't a concern. Reading fresh from disk is simpler and more reliable than caching.

[Answer]: A

---

## Question 2: Error handling for missing data files
If `data/expense_claims.csv` doesn't exist when the tool is called, should the tool:

**A.** Raise an error that explains the file is missing  
**B.** Return an empty list (treating it as "no claims")  
**C.** Log an error and return an error message in the tool result  
**D.** Other (please describe)

**Recommended:** A — Raise an error. A missing data file indicates a configuration or deployment problem, not a valid "no claims" state.

**Why:** Failing fast with a clear error message helps catch setup problems during development and deployment.

[Answer]: A

---

## Question 3: Date sorting field
The CSV has two date fields: `expense_date` (when the expense occurred) and `submitted_on` (when the claim was submitted). To sort "newest first", should the tool sort by:

**A.** `submitted_on` — when the claim was submitted to the system  
**B.** `expense_date` — when the expense actually occurred  
**C.** Other (please describe)

**Recommended:** A — Sort by `submitted_on`. This matches how employees think about claims: "What did I submit recently?"

**Why:** From a user perspective, "my newest claim" typically means "what I most recently submitted", not "the expense with the most recent date".

[Answer]: A

---

## Question 4: Amount field format
The CSV stores amounts as plain numbers (e.g., 650, 4200). The tool's description will say "amounts in rupees". Should the tool return amounts as:

**A.** Integers or floats as-is from the CSV (e.g., 650)  
**B.** Formatted strings with currency symbol (e.g., "₹650")  
**C.** Strings with commas for thousands (e.g., "4,200")  
**D.** Other (please describe)

**Recommended:** A — Return numbers as-is. The AI model can format them in natural language when presenting to users, and keeping them as numbers preserves data type for any calculations.

**Why:** Raw numbers are more flexible for downstream processing and don't assume a specific display format.

[Answer]: A

---

## Assumptions

I'm making these assumptions unless you tell me otherwise:

1. **All CSV fields are returned:** The tool returns every column from the CSV exactly as stored (claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on).

2. **Empty decided_by is returned as empty string or null:** Some claims have no value in the `decided_by` field (pending claims). I'll return this as an empty string or omit it in the JSON, whichever matches the CSV reader's behavior.

3. **Unknown employee IDs return empty list:** If the asker_id doesn't match any employee in the system, the tool returns `[]` with no error (as confirmed by `test_an_unknown_employee_gets_no_claims`).

4. **Case-sensitive employee ID matching:** Employee IDs like "E017" are matched case-sensitively.

5. **No pagination:** The tool returns all claims for an employee in one response. With the current dataset size (1-2 claims per employee), this is reasonable.

6. **UTF-8 encoding for CSV files:** The data files use UTF-8 encoding with standard CSV format (comma-separated, quoted strings where needed).

Do any of these assumptions need to be changed?
