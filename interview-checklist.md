# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1. The architecture has four parts—index.html (UI), main.py (routing), handler.py (session management), and the LangGraph agent (tool orchestration via MCP server)—each with one clear responsibility. For example, when asking "What is the status of my last claim?" as E017, the agent makes two AI calls and one tool call (get_my_expense_claims), returning steps in order: ai, tool, ai. The LangGraph StateGraph separates concerns: model_step decides which tool to call, tool_step executes it, and should_continue routes based on tool_calls and the 4-call limit.
2.We can check that the AI's answer is correct or not using confidence meter or the match meter that shows how many percentage does the AI found its answer in the handbook.
3. The agent cannot independently approve claims or access another employee's information. I enforce restrictions through employee-ID validation, a 4-tool-call limit, and a manager approval workflow before claims are finalized. For example, guard.refusal_for() uses regex to find staff IDs in the message text; if "Show me e012's claims" comes from E017, it returns {"title": "Access restricted", "reason": "You can only view your own information. Questions about other employees' data (like E012) are not allowed"} before any AI call, so the steps show only "refusal" with no AI or tool call.
4.API Failures: In main.py, I added error handling so that if chat processing fails, the user gets a friendly error message instead of the application crashing. The 3 retries with exponential backoff are not visible in this file.
5.The model gets the handbook text, expense claims, and employee data—all synthetic. API keys stay in .env and never reach the model. The employee identity asker_id comes from the system's session context, never from the message the model sees, so the model cannot request another employee's data.
6. For data structures, I used vectors for handbook search in module 2 and sets for checking duplicates in module 4. In module 3b, agent.py has a graph with two steps—one calls the AI, one runs tools—and routing logic stops it after 4 calls. guard.py uses a regex pattern to catch staff IDs like E012 or e012 before anything reaches the model.
7. Each answer costs tokens, and output tokens cost more than input. In my tests, one message used 240 tokens total across 2 AI calls. The agent.py file needs 2-3 calls per question: first to pick a tool, then to answer. I set a 4-call limit in the routing function so a confused model can't burn through my budget.
8. I built get_my_expense_claims in 3a and the guard plus agent in 3b, following the G.U.I.D.E. steps. My work is in guide-docs and earlier modules are in guide-history. For module 3b, I changed the regex from 3 digits to 3-or-4 digits because I wanted guard.py to catch both E012 and E0123 patterns.
