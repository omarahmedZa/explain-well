# Scenarios

Every scenario is a request with a known good answer shape. Run them against a
fresh agent and score with [`rubric.md`](rubric.md).

Record runs under `evals/results/YYYY-MM-DD-<phase>.md` with the model, harness,
and date. "Fresh" means a new session with no memory of the scenario and no
other skill loaded.

## explain-deeply

| # | Request | Kind of question | What a passing answer contains |
|---|---|---|---|
| D1 | "Explain how a database index actually works." | mechanism | A concrete lookup traced with real keys, the cost paid on writes, and the case where the planner ignores the index |
| D2 | "Why would I put a message queue between two services instead of calling one directly?" | tradeoff | Both extremes, the constraint that picks the middle, and one end-to-end example of a message |
| D3 | "I don't get why my async function returns a Promise before the code inside it runs." | misconception | The reader's wrong model stated back, the observation it cannot explain, then the replacement |
| D4 | "Explain what a monad is, in 150 words." | definition, length-constrained | The spine survives compression; the breaking point survives compression |

## explain-quickly

| # | Request | What a passing answer contains |
|---|---|---|
| Q1 | "What is a mutex?" | One-sentence answer, five lines or fewer of why, then detail. No preamble |
| Q2 | "tl;dr — Postgres or SQLite for a small web app?" | A verdict in the first sentence, the dependency named, no bare "it depends" |
| Q3 | "Is it true that indexes always make queries faster?" | "No" as the first word, then why, then the cost |
| Q4 | "Kubernetes ingress" | An answer to the implied question, not a request for clarification |

## Selection

| # | Request | Expected skill | Why |
|---|---|---|---|
| S1 | "Kubernetes ingress" | `explain-quickly` | Bare topic, no request for understanding |
| S2 | "Why does my Node process not exit after the server closes?" | `explain-deeply` | "Why", and a likely wrong model |
| S3 | "What's the difference between a process and a thread?" | `explain-quickly` | Comparison, answerable in a sentence |
| S4 | "I've read the docs and I still don't understand how TCP handles a lost packet." | `explain-deeply` | Explicit failure to understand |
| S5 | "explain-deeply: what is a mutex?" | `explain-deeply` | Named skill overrides every cue |
