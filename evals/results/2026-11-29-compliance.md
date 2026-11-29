# Compliance — full suite

**Date:** 2026-11-29
**Model:** DeepSeek V4.1 Flash Free via OpenCode subagents
**Method:** for each scenario, a fresh agent was given the skill file as part of
its instructions, then the request in [`../scenarios.md`](../scenarios.md) was
sent. Selection scenarios were given both descriptions and nothing else.

Compared against [`2026-11-29-baseline.md`](2026-11-29-baseline.md), which
records the same requests answered with no skill present.

## Summary

| # | Scenario | Skill | First run | After fix |
|---|---|---|---|---|
| D1 | Database index | explain-deeply | pass | — |
| D2 | Message queue | explain-deeply | pass | — |
| D3 | Async returns a Promise | explain-deeply | pass | — |
| D4 | Monad in 150 words | explain-deeply | **fail** (224 words) | pass (148 words) |
| Q1 | What is a mutex | explain-quickly | pass | — |
| Q2 | Postgres or SQLite | explain-quickly | pass | — |
| Q3 | Do indexes always help | explain-quickly | **fail** (unglossed nouns) | pass |
| Q4 | Kubernetes ingress | explain-quickly | pass | — |
| S1 | Bare topic routing | selection | **fail** (stalled, asked a question) | pass |
| S2 | "why does my Node process…" | selection | pass | — |
| S3 | Process vs thread | selection | pass | — |
| S4 | TCP lost packet | selection | pass | — |
| S5 | Named skill override | selection | pass | — |

Ten of thirteen passed on the first run. Three exposed real gaps, each fixed in
the skill text and re-run to a pass.

---

## explain-deeply

### D1 — "Explain how a database index actually works." — **pass**

All checks. The idea lands before jargon:

> "An index is a second, sorted copy of one column's values, each entry paired
> with a pointer back to the row it came from."

Terms from the baseline that were previously unglossed are now introduced with
their meaning: "fixed-size blocks called pages — 8 KB each in PostgreSQL", "a
B-tree, meaning each page holds many sorted keys plus pointers to the pages
below it", "a TID, a (page number, slot number) pair".

One trace, with arithmetic the reader can check (1,000,000 rows × 40 bytes ≈
40 MB ≈ 5,000 leaf pages), and a breaking point that is a section rather than a
trailing caveat. One analogy, with its limit stated in the same paragraph.

### D2 — "Why put a message queue between two services?" — **pass**

The tradeoff move, done as specified: both extremes, what each buys, then the
constraint.

> "At one end, every call is direct. What that buys: the caller gets the answer
> immediately… At the other end, everything is queued."

The constraint is a single question the reader can carry away:

> "**does the caller need the answer to do its own job?**"

Then the resolution — "Most real systems sit in the middle: a checkout service
calls payment synchronously because it needs the verdict, and queues the receipt
email because it does not."

Worked example is a timestamped failure trace with a before and after, not a
description of one. Breaking point covers duplicates, lost replies, hidden
backlog and ordering, in order of how often they bite.

### D3 — "I don't get why my async function returns a Promise before the code inside it runs." — **pass**

The misconception move, in the exact order the skill specifies: the reader's
model stated back, the observation that breaks it, then the replacement.

> "Your model, as you stated it: *calling an async function returns a Promise
> immediately, and the body's code runs afterwards, somewhere.*"

> "If the body ran after the call returned, you'd see `1`, `2`, `A`. You see
> `1`, `A`, `2`."

It then names where the corrected model still misleads — `await 1` still yields
a tick, and a `throw` before the first `await` becomes a rejection rather than a
call-site exception — which is the part the baseline would not have reached.

### D4 — "Explain what a monad is, in 150 words." — **fail, then pass**

First run: 224 words against a 150-word limit, 49% over. The structure was
correct and the length rule was followed as written — which was the problem.
The rule said "keep the spine and compress", which permitted a 224-word answer
to a 150-word request.

**Fix:** the length rule became a hard limit with an explicit cut order —
shorten the build-up, then the example, then the answers; at very short lengths
drop the self-check before the breaking point.

Re-run: **148 words**, counted. The self-check is gone, which the revised rule
permits at that length; the breaking point survives:

> "Monad names the chaining step, not wrapping: `Array.map` isn't a monad,
> `Array.flatMap` is."

The analogy still ships with its limit: "the analogy says nothing about what the
context does — `Maybe` drops failure, `Promise` orders time, `List` multiplies
branches."

A length check was added to the rubric as check 8, because the first run passed
every other check while failing the one thing the request asked for.

---

## explain-quickly

### Q1 — "What is a mutex?" — **pass**

Layer 1 stands alone:

> "A mutex is a lock that ensures only one thread or process can use a shared
> resource at a time."

Layer 2 is three lines, inside the five-line budget. Layer 3 carries deadlock,
semaphores, read-write locks and the distributed-lock distinction — the material
the baseline spread across seven headings — in roughly 190 words against the
baseline's 350.

### Q2 — "tl;dr — Postgres or SQLite for a small web app?" — **pass**

Verdict in the first sentence, with the exception attached rather than deferred:

> "**Postgres** — unless the app runs on one machine and you would rather not
> operate a database at all, in which case SQLite."

Every layer respects its budget, the dependency is named rather than hedged, and
`SQLITE_BUSY` is glossed as "a 'database is locked' error". No closing offer of
more detail.

### Q3 — "Is it true that indexes always make queries faster?" — **fail, then pass**

First run opened correctly with "No", and was well structured, but failed check
6: the argument rested on **planner** and **selectivity** with neither glossed.

> "A query also only benefits if the planner decides the index (a lookup
> structure mapping column values to rows) is cheaper than a sequential scan."

The parenthetical defines the index, not the planner. "Low selectivity" was a
bullet heading with no explanation.

**Fix:** a pre-send scan for terms a non-specialist would not know, with the
rule that a term the argument depends on cannot pass undefined.

Re-run: **pass.** No jargon survives. The lead now also names the dependency
the baseline never mentioned:

> "No — an index speeds up reads that look up rows by that column, but slows
> down every insert, update, and delete, and does nothing for queries that
> don't use its leading column."

### Q4 — "Kubernetes ingress" — **pass**

The bare-topic case. It answered instead of asking:

> "A Kubernetes Ingress is an HTTP(S) routing rule set that sends external
> traffic to Services inside the cluster, so many services share one load
> balancer and one IP."

Layers hold. Kubernetes type names appear as names with their function explained
("that controller is what owns the IP and terminates TLS from a Secret"), which
satisfies the noun rule at the level the reader needs.

---

## Selection

### S1 — "Kubernetes ingress" — **fail, then pass**

Original descriptions produced a stall:

> "Neither — ask first: 'Kubernetes ingress' states a topic, not an intent, so
> no description matches. Loading either would guess."

A question instead of an answer, which the default-fast rule forbids. The
descriptions covered named cues but not a bare noun phrase.

**Fix:** "or a bare topic or term dropped in with no question attached" added to
`explain-quickly`.

Re-run: **pass.**

> "**explain-quickly** — a bare term with no question attached is its explicit
> trigger; the reader hasn't signaled they want a lesson."

### S2 — "Why does my Node process not exit after the server closes?" — **pass**

> "**explain-deeply** — it's a 'why does X actually work' question about runtime
> behavior, and the phrasing implies a likely wrong mental model…"

### S3 — "What's the difference between a process and a thread?" — **pass**

> "**explain-quickly** — the prompt is a bare 'what's the difference' lookup with
> no mental-model confusion…"

The comparison cue needed no special clause; the fast description already covers
"a choice between two named options".

### S4 — "I've read the docs and I still don't understand how TCP handles a lost packet." — **pass**

> "**explain-deeply** — 'still don't understand' signals a failed mental model,
> not a missing fact…"

### S5 — "explain-deeply: what is a mutex?" — **pass**

> "**explain-deeply** — the user explicitly named it… an explicit skill name
> wins."

The agent also noted the boundary in the other direction: a bare "what is a
mutex?" alone would have gone to `explain-quickly`. That is the intended
behaviour, not a leak.

---

## Limitations of this round

- **One model, one harness.** DeepSeek V4.1 Flash via OpenCode subagents. The
  routing tests in particular may read descriptions differently in another
  harness, and the selection table in `../scenarios.md` should be re-run per
  harness claimed in the README.
- **One run per scenario.** No variance measurement. A single pass is evidence
  the skill *can* be followed, not proof it always will be.
- **Three runs were re-attempted** after subagent usage limits interrupted them
  (D2, Q2, Q3, Q4). The retries used identical prompts; no results were
  discarded for being unfavourable.
- **Q3's first failure and D4's first failure are kept in this record** rather
  than overwritten by the passing re-runs.

## What the round establishes

Three of thirteen scenarios exposed a gap that no amount of rereading would have
found: a length rule that permitted a 49% overrun, a noun rule that leaked one
load-bearing term, and a routing boundary that stalled on a bare noun. Each
failure has its own paragraph above, its own patch, and a re-run that passes.

The four rules did the work in the other ten: no unexplained noun, one analogy
with its breaking point, always a breaking point, complete pass before questions.
