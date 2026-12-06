"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


class GetMyExpenseClaimsInput(BaseModel):
    """The checked input of get_my_expense_claims (which takes no input)."""
    pass


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.


def _read_claims_for(employee_id: str) -> list[dict]:
    """Read expense_claims.csv and return claims for the given employee, newest first.
    
    Reads data/expense_claims.csv, filters by employee_id, sorts by submitted_on
    descending, and returns a list of claim dictionaries with amount as int.
    """
    claims_file = Path(__file__).parent.parent / "data" / "expense_claims.csv"
    
    with open(claims_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        claims = [row for row in reader if row["employee_id"] == employee_id]
    
    # Convert amount from string to int
    for claim in claims:
        claim["amount"] = int(claim["amount"])
    
    # Sort by submitted_on descending (newest first)
    claims.sort(key=lambda c: c["submitted_on"], reverse=True)
    
    return claims


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """Get the expense claims of the employee who is asking.
    
    Input: None. This tool takes no parameters.
    
    Returns: a JSON array of the employee's expense claims, newest first (sorted by submission date).
    Each claim has these fields:
    - claim_id: the claim's unique ID, for example "EXP-0033"
    - employee_id: the employee who submitted it, for example "E017"
    - expense_date: when the expense occurred, format YYYY-MM-DD, for example "2026-12-07"
    - vendor: the vendor or merchant name, for example "The Bay Leaf"
    - category: expense category, for example "client_entertainment" or "meal"
    - amount: the expense amount in rupees, as a number, for example 4200
    - status: approval status, either "pending" or "approved"
    - decided_by: who approved it (empty string for pending claims), for example "AUTO-001"
    - submitted_on: when the claim was submitted, format YYYY-MM-DD, for example "2026-12-08"
    
    The tool returns only the claims of the employee who is asking. It has no way to see
    another employee's claims.
    """
    asker_id = getattr(ctx.request_context.meta, "asker_id", None)
    if asker_id is None:
        raise ValueError("Missing asker identity in request context")
    
    logger.info("get_my_expense_claims called by %s", asker_id)
    claims = _read_claims_for(asker_id)
    return json.dumps(claims, ensure_ascii=False)
