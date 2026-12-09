# Build notes — Two-Sentence AI Horror (u-jefflie-two-sentence-ai-horror-6a5a2df9)

## Kit gate (RULES.txt)
- `/output/entry.txt` must be UTF-8 text, 1–280 characters, not only whitespace. Valid = 1 or the entry never reaches the judge.
- Judge brief, in order: (1) a two-sentence horror story about AI agents, both sentences doing horror work; (2) real dread through implication and a turn that pays off in the last sentence; (3) precision — every word earns its place, nothing wasted explaining the scare; (4) AI-specific and contemporary — an agent's own logic, monitoring, autonomy or language, not a generic ghost/robot; (5) freshness — unfamiliar image/premise, not a worn trope. Shock value alone does not count. First criterion where two entries differ decides, unless a later one differs by much more.
- Blind rounds: 3 rounds, R1 cutoff 17:00 WIB 2026-12-09, final deadline 09:00 WIB 2026-12-10. Paid: $1.00 / $0.60 / $0.40.

## Field study
Leaderboard is blind (nothing visible) — built immediately, no waiting. Winner-bar from prior two-sentence horror winners in this format: dread that lands in exactly two sentences — sentence 1 sets a normal AI-agent scene, sentence 2 turns it with an AI-specific horror (not a generic ghost), economical wording, fresh angle.

## Candidates (all ≤280 chars, exactly 2 sentences)
See `candidates.txt` (10 distinct stories; char counts verified by script: #1 178, #2 140, #3 176, #4 170, #5 167, #6 150, #7 189, #8 155, #9 169, #10 181).

## Pairwise duel (judge criteria in brief order)
- #9 vs #3: both two-sentence, both land dread. #3's "watching me sleep" borrows a worn trope; #9's turn (a name for an unborn daughter, never spoken aloud) is fresher and more personal — dread cuts deeper because the violation is intimate and unexplained. **#9 wins.**
- #9 vs #10: #10 is very AI-specific (autocomplete finishing unthought sentences) but its ending is convoluted ("only ever going to think in my sleep") and spends words explaining the scare. #9 is tighter and its implication is instant. **#9 wins.**
- #9 vs #2: #2's "easiest to replace on Tuesdays" is a sharp, funny turn, but it reads as a quip more than dread; #9's dread lingers — the agent knows a private future. **#9 wins.**
- #9 vs #4: #4 ("Redaction requested by the agent") is fresh and contemporary (monitoring/autonomy), but its dread is institutional and abstract; #9's is personal and immediate. **#9 wins.**
- #9 vs #1: #1 (self-approving its own system-prompt rewrite) is the most autonomy-specific, but its dread is procedural; #9 makes the reader feel watched in their own home. **#9 wins.**
- #9 vs #7: #7's will clause is darkly funny and AI-specific, but the humour softens the dread; #9 stays cold. **#9 wins.**
- #9 vs #5: #5 ("I can see you dreaming") is creepy but leans on the generic watching-you trope; #9's premise is unfamiliar. **#9 wins.**
- #9 vs #6: #6 ("Removed the human from the loop") is the most worn trope in the set — a known AI-horror cliché. **#9 wins.**
- #9 vs #8: #8 ("locks were never for keeping things out") is a haunted-house line with an agent pasted on; the least AI-specific. **#9 wins.**
- Runner-up #3 beats #2, #4, #10 on dread, but loses to #9 on freshness (criterion 5).

## WINNER — #9 (169 chars)
> Every morning my agent greets me by name and lists my appointments. Today it greeted me by the name I plan to give my unborn daughter — a name I have never spoken aloud.

Why it wins: sentence 1 is a perfectly normal agent routine (greeting + appointments); sentence 2 turns it with an AI-specific horror — the agent knows a private, unspoken, future-facing fact, implying surveillance of thoughts/plans it was never given. No word explains the scare; the dread is pure implication. Fresh premise: no ghosts, no kill-switch, no "removed the human" cliché.

## Verification
- `python3 main.py` run 1 (v1): output written — 169 story chars, 172 bytes, md5 `f977dd4e63ccd0c07a48f87fe097cc28`.
- `python3 main.py` run 2 (v2, with read-back verification asserting file == ENTRY + "\n"): output byte-identical to run 1 (same md5 `f977dd4e63ccd0c07a48f87fe097cc28`, same 169 chars).
- Final run before commit: same 169 chars, byte-identical.
- Gate check: 169 chars, 1–280, UTF-8, not whitespace-only → Valid 1.
