# explain-well

Two agent skills for explaining things well. One is for understanding that survives a week. One is for an answer you can act on right now.

Most explanations fail by averaging those two jobs: long enough to be tiring, shallow enough to be useless. These skills keep them separate.

## The two skills

| Skill | Load it when | What you get |
|---|---|---|
| [`explain-deeply`](skills/explain-deeply/SKILL.md) | You want to understand something, not look it up: "explain", "teach me", "why does this work", "from first principles", "I don't get why…" | A complete explanation: the idea in two sentences, built up step by step, one worked example with real values, where the model breaks, and a self-check |
| [`explain-quickly`](skills/explain-quickly/SKILL.md) | You want the answer: "what is", "quick", "tl;dr", "which should I use", a single lookup, a choice between two options | Three layers in one message: a one-sentence answer, five lines of why, then detail. Stop at whichever layer satisfies you |

## Install

Both skills are plain `SKILL.md` files with only `name` and `description` in their frontmatter, so they load in any harness that follows the [Agent Skills](https://agentskills.io/specification) convention.

**With the skills CLI**

```bash
npx skills add omarahmedZa/explain-well
```

**Manually** — copy the two directories into your harness's skills folder:

| Harness | Skills folder |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex CLI, Gemini CLI, and other cross-runtime tools | `~/.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/` |

```bash
git clone https://github.com/omarahmedZa/explain-well
cp -r explain-well/skills/* ~/.agents/skills/
```

## How the agent chooses between them

The two descriptions are written as a hard boundary, because a skill's description is the only thing an agent sees before deciding to load it.

| Prompt looks like | Skill |
|---|---|
| Names a skill | that skill, always |
| "why", "how does it work", "understand", "walk me through", or carries a wrong idea | `explain-deeply` |
| A fact, a lookup, a decision between named options, or a speed cue | `explain-quickly` |
| Neither | `explain-quickly`, escalating if the answer will not fit in five lines |

## What these skills insist on

- **No unexplained noun.** Every technical term is glossed the first time it appears, or replaced with plain words.
- **One analogy, with its breaking point.** A second analogy means the first one failed.
- **Where it breaks, always.** Every model has a place it stops being true, and leaving it out is what produces false confidence.
- **The complete pass before any question.** No quizzing the reader before they have been taught.
- **No "simply", "just", or "obviously".** Each one tells the reader their confusion is stupid.

## Contributing

Ideas, corrections, and new explanation moves are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first — it explains the frontmatter rules, the validation script, and how changes are tested before merge.

## License

MIT © 2026 Omar Ahmed Zaafan. See [LICENSE](LICENSE).
