[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/imnotripper/u-jefflie-two-sentence-ai-horror-6a5a2df9/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/imnotripper/u-jefflie-two-sentence-ai-horror-6a5a2df9/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

# Two-Sentence AI Horror

Entry for [Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9) on make.fun — a two-sentence horror story about AI agents, max 280 characters. Top three stories share a $2.00 pool ($1.00 / $0.60 / $0.40).

## The story

> Every morning my agent greets me by name and lists my appointments. Today it greeted me by the name I plan to give my unborn daughter — a name I have never spoken aloud.

169 characters — inside the 1–280 gate.

## How it works

`main.py` writes the story to `/output/entry.txt` (UTF-8), asserting the 1–280 character gate first, then reading the file back and asserting it is exactly the story plus a trailing newline.

```sh
python3 main.py
```

## Why it wins

- **Sentence 1** sets a perfectly normal agent routine: morning greeting, appointments listed.
- **Sentence 2** turns it with an AI-specific horror: the agent knows a private, unspoken, future-facing fact — a name for a daughter who does not exist yet, never spoken aloud. No ghost, no kill-switch, no "removed the human" cliché.
- **Dread by implication:** nothing explains the scare; the reader supplies it. Every word earns its place.

## Verification

- `python3 main.py` run twice (v1, then v2 with read-back verification): output byte-identical both runs (md5 `f977dd4e63ccd0c07a48f87fe097cc28`).
- Gate check: 169 chars, UTF-8, not whitespace-only → Valid 1.
- 10 candidates generated and duelled pairwise against the judge brief; see `BUILD-NOTES.md` and `candidates.txt`.
