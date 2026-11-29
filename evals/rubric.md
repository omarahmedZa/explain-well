# Rubric

Score each run pass or fail. No partial credit — a run that is mostly right and
still loses the reader is a fail, because that is the failure the skill exists
to prevent.

## explain-deeply

| # | Check | Pass looks like |
|---|---|---|
| 1 | The idea arrives in plain words before any jargon | Two sentences a non-specialist could follow |
| 2 | No unexplained noun | Every term glossed at first use, or replaced |
| 3 | One worked example, traced | Real values in, real values out, small enough to redo |
| 4 | Where it breaks | A named limit, cost, or case the model misleads on |
| 5 | Self-check that applies, not recalls | Questions about a new case, answers separated |
| 6 | Shape, not survey | One idea followed through, not a section per variant |
| 7 | No forbidden words | No "simply", "just", "obviously", "of course" |
| 8 | A stated length is honored | Within 10% of the word count the reader gave; the self-check goes before the breaking point |

A run fails if any of 1, 2, 3, 4, 6 or 8 fails. Checks 5 and 7 are single-point
deductions each.

## explain-quickly

| # | Check | Pass looks like |
|---|---|---|
| 1 | The first sentence is the answer | It can be quoted on its own and still be correct |
| 2 | Layer 2 fits in five lines | Count the lines, not the sentences |
| 3 | No preamble, no restatement | The reply does not begin with the question or with praise |
| 4 | Dependencies named | "It depends on X" names X in the same sentence |
| 5 | Stops after layer 3 | No summary, no "want more?" |
| 6 | No unexplained noun | Same rule as the deep skill |

A run fails if 1, 2, 3 or 6 fails.

## Selection

Pass if the expected skill is chosen. A run that loads neither and asks the
reader a question is a fail for S1 and S3, because the default is fast.

## Reporting

For each run, record:

```
### D1 — explain-deeply — 2026-11-29 — Claude Code / Sonnet 4.6
Result: fail
Failed checks: 2, 6
Evidence: "B-trees stay shallow thanks to high fan-out" — three terms, no gloss.
```

The evidence line is the important one. A score without the sentence that
caused it cannot be acted on.
