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

1. The architecture has index.html (UI), main.py (routing), handler.py (session), and agent.py (LangGraph with model_step and tool_step). For E017's claim query, it shows steps: ai, tool, ai—2 AI calls, 1 tool call.
2.We can check that the AI's answer is correct or not using confidence meter or the match meter that shows how many percentage does the AI found its answer in the handbook.
3. The guard in guard.py blocks requests for other employees' data using regex, before the AI even sees the message. If E017 asks "Show me e012's claims," they get a refusal with no AI or tool steps. The agent also stops at 4 calls to prevent runaway costs. In Module 4, I made sure the claim decision happens in plain Python code—decide_claim() can't call the AI, read files, or touch the database. It just looks at the numbers and returns approved, refused, or manager_review. So even if someone prints "pre-approved" on a receipt, the code decides based on the facts, and you can't trick it.
4.API Failures: In main.py, I added error handling so that if chat processing fails, the user gets a friendly error message instead of the application crashing. The 3 retries with exponential backoff are not visible in this file.
5.The model gets the handbook text, expense claims, and employee data—all synthetic. API keys stay in .env and never reach the model. The employee identity asker_id comes from the system's session context, never from the message the model sees, so the model cannot request another employee's data.
6. For the handbook search I used vectors so it finds meaning, not just matching words. For checking duplicates I use sets—way faster than comparing every claim one by one. In Module 3b I built the agent as a graph with two nodes and a 4-call limit so it can't loop forever. The guard catches staff IDs like E012 with a regex pattern before the AI sees them. In Module 4, the duplicate check builds a set of (vendor, date) pairs from the employee's earlier claims. I normalize the vendor names—uppercase and squash extra spaces—so "Cafe  Aroma" matches "CAFE AROMA". Then checking if a claim is a duplicate is just one set lookup, doesn't matter if there are 10 claims or 10,000.
7. One answer used 240 tokens across 2 AI calls in my tests. agent.py needs 2-3 calls per question: pick tool, then answer. The 4-call limit stops runaway costs.
8. I built get_my_expense_claims in 3a and guard/agent in 3b using G.U.I.D.E. tracked in guide-docs. I changed the regex to catch 3-or-4 digits (E012 and E0123) instead of just 3.
