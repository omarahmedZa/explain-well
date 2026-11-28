# Contributing to explain-well

Thanks for taking the time. This repo is two skills, and the bar for changing them is the same bar they set for explanations: nothing vague, nothing unexplained, nothing that only works on one harness.

## Ways to contribute

- **Report a bad explanation.** Open an issue with the request you made, the answer you got, and the point where it lost you.
- **Propose an explanation move.** A new way of structuring an explanation that works better for a kind of question the current table handles badly.
- **Fix wording.** Clearer rules, better examples, tighter failure tables.
- **Add a harness.** A tested install path for an agent runtime not listed in the README.

## Ground rules for a skill

Every `SKILL.md` must pass `scripts/validate_skills.py`. The rules it enforces, and the ones it cannot:

1. **Frontmatter is exactly `name` and `description`.** No `license`, no `allowed-tools`, no `metadata`. Harnesses disagree about unknown keys, and a skill that loads in one agent but not another is worse than no skill.
2. **`name` matches its directory** and is lowercase letters, digits, and single hyphens.
3. **`description` starts with "Use when"**, is at most 1024 characters, third person, and states only the situations that should trigger the skill. It must not summarise what the skill does — an agent that reads a workflow summary follows the summary instead of loading the skill.
4. **Body is 200 lines or fewer.** If it needs more, the detail belongs in a sibling reference file.
5. **No collapsible HTML.** Some harnesses print it as raw markup.
6. **Relative links resolve.**
7. **No unexplained noun.** Every technical term in the skill text is glossed at first use. This one is reviewed by a human, not the script.

## Changing a skill is a test-first change

Skill text is instructions that change model behaviour, so a change without evidence is a guess. For any behavioural change:

1. **Record the failure.** Run the scenario against a fresh agent *without* your change, and save the output under `evals/results/` with the date, model, and harness.
2. **Make the smallest change that fixes it.** One failure, one fix.
3. **Re-run the same scenario with the change.** Save that too.
4. **Close the loophole.** If the agent found a way around the rule, add the counter and re-run.

The rubric is in [`evals/rubric.md`](evals/rubric.md). Scenarios are in [`evals/scenarios.md`](evals/scenarios.md).

## Before opening a pull request

```bash
python3 scripts/validate_skills.py
```

Then confirm:

- [ ] The validator passes.
- [ ] Every changed skill has a before/after run in `evals/results/`.
- [ ] The README table still describes what the skills actually do.
- [ ] No harness-specific tool names appear in a skill body (`Read`, `Bash`, `TodoWrite`, and friends). Say "read the file", not "use the Read tool".
- [ ] Commit messages are imperative and scoped: `explain-deeply: require a breaking point for every model`.

## Style

- British or American spelling, but be consistent within a file.
- Second person, present tense: "Write the answer first", not "the answer should be written".
- Tables for anything with two or more columns of meaning. Prose for anything that needs a reason.
- No emoji in skill text.

## Code of conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
