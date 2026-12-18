# Brief Extraction

Read every page. TryBuzzer briefs usually follow this shape; fields vary and **must be read per brief, never assumed**.

## Fields to extract

Campaign name | CPM | min views | max views | Mentions (Threads) | Platform | Hashtag limit and listed hashtags | Threads topic/community | Account niche | Account eligibility (age, gender, photo, name, personal account) | Objective(s) | Mandatory keywords (+ casing, pick-one vs all) | Mandatory topics | Main messages | Do's | Don'ts | Visual requirement (required / optional / not needed) | Video/reference links + timestamps | Reference posts ("example only, do not copy") | Language requirements and AI-prompt hints | Rules (a-l) | Claim steps and deadline | Penalties.

## Classification

- **HARD_RULE**: wording like WAJIB, HARUS, harus, minimal/maksimal, "pilih salah 1". Validate mechanically if possible.
- **PROHIBITION**: Dilarang, Jangan, Hindari (strong), no X. Mechanical if it concerns text; otherwise user confirmation.
- **SOFT_RULE**: "sebaiknya", tone advice, "jangan terlalu...", "tidak perlu semua informasi". Judge qualitatively; report as WARNING, never FAIL.
- **OPTIONAL**: "tidak wajib", "bisa juga", "boleh".
- **UNKNOWN**: a field shown as "-", missing, or contradicting another line.

`-` in a table cell means **not specified**, not "none allowed". Record as UNKNOWN/not specified and do not invent a requirement (e.g. Friday lists hashtag max 5 but no listed hashtags: the cap applies, no tag is mandatory).

## Rule record

`{id, text, source, class, validation: mechanical|manual|judgment, severity: FAIL|WARNING|INFO, needs_confirmation}`. IDs: campaign prefix + number (F-01, S-01, M-01).

## Conflict handling

Quote both lines, mark UNKNOWN, and ask. Example seen in fixtures: a brief lists a mention handle in its table but a Do/Don't line says the brand need not be mentioned. Do not pick silently; the default is to include nothing that could violate either reading and to ask the user.

## Rules shared across TryBuzzer briefs (still verify per brief)

Organic only (no ads/boost/view bots/FYP services); posts must not be deleted during the campaign; no stealing/copying other creators or identical reply text; no misleading posts; no clickbait or context-cut clips; claim only after min views, within H+7 of upload; include all required hashtags/mentions/verification code in the caption **if the brief requires them**. Treat these as per-brief facts: copy them into each profile from that brief's own text.
