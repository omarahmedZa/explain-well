# Compliance — skills present

**Date:** 2026-11-29
**Model:** DeepSeek V4.1 Flash Free via OpenCode subagents
**Method:** the skill file was given to a fresh agent as part of its
instructions, then the same request as the baseline was sent. Answers recorded
verbatim where quoted.

Compared against [`2026-11-29-baseline.md`](2026-11-29-baseline.md).

---

## D1 — "Explain how a database index actually works."

**Result: pass**
**Checks:** 1 ✓ 2 ✓ 3 ✓ 4 ✓ 5 ✓ 6 ✓ 7 ✓

Check 1 — the idea in plain words, before any jargon:

> "An index is a second, sorted copy of one column's values, each entry paired
> with a pointer back to the row it came from."

Check 2 — terms glossed at first use, including the ones the baseline dropped:

> "fixed-size blocks called pages — 8 KB each in PostgreSQL"
> "a B-tree, meaning each page holds many sorted keys plus pointers to the pages
> below it"
> "a TID, a (page number, slot number) pair saying precisely where the row sits"
> "the planner (the component that picks an execution plan per query)"

Check 3 — one trace, real values, small enough to redo. The baseline had a
`SELECT` example; this has an `EXPLAIN` pair with real costs and timings, a page
count arithmetic that the reader can check (1,000,000 rows × 40 bytes ≈ 40 MB ≈
5,000 leaf pages), and a step-by-step account of the four page reads.

Check 4 — the breaking point is a section, not a trailing caveat:

> "An index is for finding few rows, not many. Shape matters too: `WHERE email
> LIKE '%gmail.com'` cannot use this index..."

Check 5 — the self-check applies the idea to new cases (low-cardinality column,
leading wildcard, leftmost prefix) and the answers are separated under their own
heading.

Check 6 — one idea, followed through. The baseline's eight sections are gone;
`GIN`, `GiST`, `LSM` and `Bloom filter` do not appear at all, because they were
never needed.

One analogy, with its limit stated in the same paragraph:

> "Where the analogy stops: a book index is written once by a person and never
> changes, while a database index has to absorb every insert and delete the
> instant it happens."

---

## Q1 — "What is a mutex?"

**Result: pass**
**Checks:** 1 ✓ 2 ✓ 3 ✓ 4 ✓ 5 ✓ 6 ✓

Layer 1, a sentence that stands alone:

> "A mutex is a lock that ensures only one thread or process can use a shared
> resource at a time."

Layer 2 is three lines — inside the five-line budget — and carries the reason
with a concrete failure ("one update silently vanishes").

Layer 3 holds the detail the baseline spread across seven headings: deadlock and
its usual fix, semaphores and read-write locks, and the distributed-lock
distinction.

Total: ~190 words, down from ~350, and the reader can stop after line one.

---

## Selection

### S1 — "Kubernetes ingress" — **fail, then pass after refactor**

First run, with the original `explain-quickly` description:

> "Neither — ask first: 'Kubernetes ingress' states a topic, not an intent, so
> no description matches."

The agent stalled and asked a question, which the default rule forbids. The
description covered named cues but not a bare noun phrase.

**Refactor:** added "or a bare topic or term dropped in with no question
attached" to the `explain-quickly` description.

Re-run:

> "**explain-quickly** — a bare term with no question attached is its explicit
> trigger; the reader hasn't signaled they want a lesson."

**Result: pass.**

### S2 — "Why does my Node process not exit after the server closes?" — **pass**

> "**explain-deeply** — it's a 'why does X actually work' question about runtime
> behavior, and the phrasing implies a likely wrong mental model (that closing
> the server should be enough for exit), which needs more than a five-line
> lookup answer."

The agent read the same cue the description was written around, including the
misconception clause.

---

## Not yet measured

D2, D3, D4, Q2, Q3, Q4 and S3–S5 are defined in [`../scenarios.md`](../scenarios.md)
and not yet run. They are the next round, not a claim of coverage.

## What the round established

The five baseline failures each have a counter in the skill text, and the
counters were followed without the agent needing to be told which failure it was
avoiding. The one hole found was in the routing boundary, not the explanation
rules, and it closed with one clause in a description.
