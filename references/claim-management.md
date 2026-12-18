# Claim Management

All figures come from the active profile's `claim` block (copied from that brief). Never reuse another campaign's numbers.

## Checklist to display

CPM | min views | max views | estimated payout formula | claim deadline (typically "H+7 from upload date" if the brief says so; compute the actual date only if the user gives the upload date) | submission materials (link, caption, current views, screenshot proof if asked) | required hashtags/mentions/verification code (only if the brief requires) | verification requirements | posting restrictions.

## Payout estimate

`estimate = min(views, max_views) / 1000 * CPM`, and `0` if views < min_views.
Use `python scripts/validate_post.py --profile profile.json --views N`. State the assumptions: (1) the brief does not say whether views above max are ignored, so the estimate caps at max (UNKNOWN, flag it); (2) TryBuzzer's own verification and views counting decide the real payout. Label it "estimate only, not a promise of approval or payment".

## Warnings to show (only if present in the brief)

- Do not claim before min views are reached.
- Do not delete the post during the campaign period.
- Do not edit in ways that remove required elements after posting; if the brief is silent on editing, say so instead of asserting a rule.
- No ads/boosting/FYP services/view bots; views must be organic.
- Account eligibility rules (e.g. personal account, real name/photo, age/gender, niche) are user-confirmed.
- Claim deadline missed = rejection.
- Suspicious activity may lead to blacklist.

## Never

Promise views, engagement, approval, or payment. Suggest fake engagement, buying views, or asking friends to inflate numbers.
