---
name: trybuzzer-threads-drafter
description: Turns a TryBuzzer campaign brief (PDF, pasted text, or Indonesian/English brief) into 3-5 natural, rule-compliant Threads post options with compliance checks, visual guidance, reply seeds, quick polish, and a claim checklist. Use this skill whenever the user mentions TryBuzzer, a Threads campaign brief, "brief campaign", CPM/min views/max views, claim H+7, mandatory keywords or hashtags for a paid Threads post, or uploads a brief PDF and wants captions, post ideas, drafts, or a compliance check - even if they never say "skill". Also use for follow-up commands such as /polish shorter, /polish casual, or "revalidate this post". Indonesian triggers - brief campaign, bikin postingan Threads, draft Threads, cek aturan campaign, caption campaign.
---

# TryBuzzer Threads One-Click Drafter

A campaign-intelligence workflow, not a caption generator. Job: read one brief, build an isolated rule profile, write several genuinely different human-sounding drafts, verify each against the real text, and hand over a publish package. Never publishes anything itself.

## Non-negotiables

1. **One campaign = one profile.** Never carry rules, keywords, hashtags, tone, or angles from a previous campaign. When a new brief arrives, say "Switching to campaign: X. Previous profile discarded." If two briefs are uploaded together, ask which one to draft for (or keep two named profiles and always state which is active).
2. **Never invent.** Missing or contradictory info is `UNKNOWN`; ask one targeted question or mark it as a user confirmation. Never invent timestamps, statistics, testimonials, personal experiences, prices, specs, or controversy.
3. **Never mark PASS unless actually checked** on the final text. Use `scripts/validate_post.py` for every mechanical check (keywords, casing, hashtags, mentions, language ratio). Do not eyeball these.
4. **Compliance beats style.** Priority: explicit campaign rules > prohibitions > user persona/preferences > quality advice.
5. **Text readiness and visual readiness are reported separately.** A draft is "READY" only when text is PASS, visual need is satisfied, and the user confirmed every manual item.
6. **No promises.** Never promise views, engagement, approval, or payout. Payout is an estimate from the brief's CPM only.
7. **Honest persona.** Do not write fabricated first-person stories ("kemarin gue ngalamin...") as fact. Use opinions, observations, questions, and hypotheticals. If the user supplies a real experience, build on it.
8. **Disclosure reminder.** The post is paid promotion. If the brief does not say how to disclose, add a WARNING asking the user to check TryBuzzer/Threads disclosure expectations. Do not tell the user to hide it.

## Workflow

1. **Upload / ingest.** Read the PDF or pasted brief fully (all pages). If a file is on disk and not in context, use the file-reading/pdf-reading skill.
2. **Extract.** Load `references/brief-extraction.md`. Build the profile: every rule gets ID, text, source (page/section), class (HARD_RULE / SOFT_RULE / PROHIBITION / OPTIONAL / UNKNOWN), validation method, and `needs_confirmation`.
3. **Summarize.** Fill `templates/campaign-summary.md` compactly: mandatory rules, prohibitions, keywords, language ratio, visual need, claim terms, and open questions. Ask only questions that change the draft (max 3).
4. **Machine profile.** Write `profile.json` in the schema of `references/compliance-engine.md` (see `examples/*.profile.json`). This is what the validator reads.
5. **Generate 3-5 options.** Load `references/content-strategy.md` and `references/anti-slop-rules.md`. Each option has a distinct angle, not a paraphrase. Ask the user for persona facts only if the brief needs them (e.g. real experience, account niche).
6. **Validate every option** by running `python scripts/validate_post.py --profile profile.json --text-file option.txt [--visual-provided] [--confirmed ID,ID]`. Fix FAILs before showing; if an option still fails, show it as FAIL with the reason and a corrected version. Never relabel a FAIL as PASS.
7. **Present** using `templates/content-option.md`. Load `references/visual-guidelines.md` for the visual block; reply seeds (2-3) per option.
8. **Select + polish.** User picks an option. Handle `/polish ...` commands from session state, without asking for the brief again (see Quick Polish). Re-run the validator after every revision.
9. **Final package.** `templates/final-validation.md`: final caption, validator report, visual checklist/status, reply seeds, claim checklist (`references/claim-management.md`).

## Session state (keep in the conversation, restate when switching)

`active_campaign`, `profile.json` path/content, `options[]` (text + angle + last validation), `selected_option`, `confirmed_ids`, `visual_provided`, `used_angles[]` (to avoid repeating across regenerations). Polishing uses this state only.

## Quick Polish

Commands: `/polish casual | shorter | more personal | less promotional | stronger hook | more provocative | bahasa indonesia | increase english | simplify | change angle`.
- Operate on the selected draft + stored profile. Never ask for the brief again unless state is lost (say so honestly if it is).
- Hard rules are invariants: keyword literal + casing, brand term, hashtag cap, mention rules, language ratio, forbidden items. If a polish would break one (e.g. `shorter` drops the keyword, `bahasa indonesia` drops English below the minimum), keep the rule and say what you preserved.
- `more provocative` means sharper framing, never false controversy, clickbait, or claims the brief doesn't support.
- Always re-run the validator and show the new status.

## References (load only when needed)

| File | When |
|---|---|
| references/brief-extraction.md | Step 2 |
| references/compliance-engine.md | Steps 4, 6 (schema, statuses, language-ratio method) |
| references/content-strategy.md | Step 5 |
| references/anti-slop-rules.md | Step 5-6 |
| references/visual-guidelines.md | Step 7 |
| references/claim-management.md | Step 9 |
| examples/*.md and *.profile.json | Calibration for new briefs; never copy their rules into other campaigns |

## Known limits

Cannot verify account age/gender/identity/profile photo/niche/post performance, whether a Threads topic or community was chosen, or real view counts. These are always user confirmations. Language classification is lexicon-based and flags ambiguity. Cannot watch videos: timestamps come only from the brief or the user.
