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
6. Data Structures: I used vectors for semantic search in module 2, sets for fast duplicate and rule-ID checks in module 4, and a state machine to manage claim approvals in module 5. In module 3b, agent.py uses a LangGraph StateGraph with two nodes (model_step and tool_step) and conditional routing in should_continue that checks ai_calls < MAX_AI_CALLS, preventing infinite loops. guard.py uses regex pattern matching with re.findall() to extract staff IDs before any AI call.
7. The total cost depends on input and output tokens, output tokens generally cost more than input tokens. In module 3b's tests, the fake model returned 100 input tokens and 20 output tokens per call (120 total), and with 2 AI calls that's 240 total tokens. The agent in agent.py needs 2-3 AI calls per message: first call decides which tool, tool executes, second call answers from results. The 4-call limit in should_continue (ai_calls < MAX_AI_CALLS) prevents runaway costs.
8. Built get_my_expense_claims in Module 3a and the guard/agent in Module 3b, following G.U.I.D.E. workflow tracked in guide-docs/ with full audit trail. Each module's work is in guide-history/ (module-1, module-2, module-3a folders) and commits are tagged in Git. In module 3b, I changed Question 1 answer from A to D to match E### with 3 or 4 digits (not just 3), implementing `r'\bE\d{3,4}\b'` in guard.py instead of the recommended `r'\bE\d{3}\b'`.
