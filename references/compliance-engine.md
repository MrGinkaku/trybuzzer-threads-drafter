# Compliance Engine

## Statuses

- **PASS** every mechanically verifiable mandatory rule is satisfied on the actual text.
- **WARNING** needs user confirmation, external verification, or a judgment call (soft rules, ambiguity, numeric claims to source-check, borderline language ratio).
- **FAIL** at least one mandatory rule is violated. Always give the violation and a fix.
- Not checked = never PASS. Manual items are listed as *pending confirmation* until the user confirms them.
- Readiness: `READY` only if text PASS (or only soft warnings accepted), visual satisfied, and no pending confirmations. Otherwise `NOT_READY`, with the reason list.

## profile.json schema

```json
{
 "campaign_id": "friday", "name": "...",
 "claim": {"cpm": 6000, "min_views": 3000, "max_views": 200000,
           "deadline": "H+7 from upload date", "notes": ["..."]},
 "neutral_terms": ["Fridaysocialapp", "UI"],
 "visual": {"mode": "required|optional|not_needed", "note": "..."},
 "rules": [ {"id": "F-01", "type": "...", "severity": "FAIL|WARNING", "source": "p2", "description": "...", ...type fields} ]
}
```

## Rule types (validator-supported)

| type | fields | result |
|---|---|---|
| required_term | term, case_sensitive | FAIL if absent (hashtags/URLs/mentions stripped first). Case mismatch: WARNING if case_sensitive false |
| required_any_literal | terms[] | FAIL unless at least one term appears literally (case-sensitive) in body; hashtags stripped so `#SPinjam` never counts as `spinjam`. A term that is a URL is matched on the raw text |
| max_term_count | term, max | WARNING if exceeded (anti-promotional) |
| forbidden_regex | pattern, flags, message | FAIL if matches |
| required_mention | handle | FAIL if absent |
| max_hashtags | n | FAIL if more |
| allowed_hashtags | tags[] | WARNING for hashtags outside the brief's list |
| min_english_ratio | threshold, ambiguity_margin | see below |
| review_flag | pattern, message | WARNING if matches (e.g. numbers needing a source) |
| manual_confirm | description | pending until its ID is passed via `--confirmed` |

Add new campaign-specific rules by composing these; no code change needed.

## Language ratio method (transparent)

1. Remove URLs, hashtags, @usernames, numbers, emoji, punctuation, and `neutral_terms` (brand/proper nouns).
2. Tokenize alphabetic words, lowercase.
3. Classify with `scripts/lexicon.py`: `en` (English lexicon only), `id` (Indonesian/slang lexicon only), `ambiguous` (in both), `unknown` (in neither).
4. **strict ratio** = en / (en + id + unknown) (unknown counted against you). **lenient ratio** = en / (en + id).
5. strict >= threshold: PASS. Only lenient >= threshold: WARNING listing the unknown words. lenient < threshold: FAIL.
6. Ambiguous and unknown words are always printed so the user can judge. Words in English inside Indonesian affixes ("di-share", "nge-match") are `unknown` unless split with a hyphen; prefer clean English words when a minimum is required. Keep a margin of 5+ points above the threshold.

## Rule precedence and isolation

The validator takes exactly one profile per run. Never merge profiles. If a text is validated against the wrong profile, results are meaningless: always print `campaign_id` in the report header.
