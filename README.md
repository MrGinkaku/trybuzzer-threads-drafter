# TryBuzzer Threads One-Click Drafter (Claude Skill)

## Install
- **Claude.ai / Claude app:** Settings > Capabilities > Skills > upload `trybuzzer-threads-drafter.zip` (or the `.skill` file). Needs code execution enabled so the validator can run.
- **Claude Code:** unzip into `~/.claude/skills/trybuzzer-threads-drafter/` (or `.claude/skills/` in a project).

## Use
1. Upload a TryBuzzer brief PDF (or paste it): "Bikin draft Threads dari brief ini."
2. Review the compact campaign summary, answer at most 3 questions.
3. Pick one of the 3-5 options. Refine with `/polish shorter`, `/polish casual`, `/polish increase english`, etc.
4. Attach the visual if required, confirm the manual items, get the final package + claim checklist.
Then post manually on Threads; the skill never publishes.

## Validator CLI (stdlib only, Python 3.8+)
```
python scripts/validate_post.py --profile examples/friday-campaign.profile.json --text-file post.txt --format md
python scripts/validate_post.py --profile examples/friday-campaign.profile.json --views 10000
python tests/run_tests.py
```
Flags: `--visual-provided`, `--confirmed F-10,F-11`, `--format json|md`.

## New campaigns
No core change needed: extract the brief into a new `<id>-campaign.profile.json` using the rule types in `references/compliance-engine.md`.

## Known limitations
Lexicon-based language detection (unknown/ambiguous words reported, extend `scripts/lexicon.py`); cannot open Google Drive links, watch videos, or verify account identity, niche, topic selection, or real view counts; payout is an estimate; ambiguous briefs need user answers.
