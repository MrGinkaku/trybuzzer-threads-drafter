#!/usr/bin/env python3
"""Deterministic compliance validator for TryBuzzer Threads drafts.
Usage:
  python validate_post.py --profile P.json --text-file post.txt [--text "..."]
        [--visual-provided] [--confirmed ID,ID] [--format json|md] [--views N]
Only the single profile passed in is applied (campaign isolation).
"""
import argparse, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lexicon import EN_ONLY, ID_ONLY, AMBIGUOUS  # noqa: E402

URL_RE = re.compile(r"https?://\S+")
HASHTAG_RE = re.compile(r"(?<![\w&])#\w+", re.UNICODE)
MENTION_RE = re.compile(r"(?<![\w.])@[\w.]+")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'’\-]*")


def strip_all(text, extra=()):
    t = URL_RE.sub(" ", text)
    t = HASHTAG_RE.sub(" ", t)
    t = MENTION_RE.sub(" ", t)
    return t


def body_text(text):
    """Text with hashtags and mentions removed (URLs kept for URL-literal keywords)."""
    return MENTION_RE.sub(" ", HASHTAG_RE.sub(" ", text))


def language_ratio(text, neutral_terms):
    t = strip_all(text)
    for n in neutral_terms:
        t = re.sub(re.escape(n), " ", t, flags=re.IGNORECASE)
    words = [w.lower().strip("-'’") for w in WORD_RE.findall(t)]
    words = [w for w in words if w]
    en, idn, amb, unk = [], [], [], []
    for w in words:
        wn = w.replace("’", "'")
        if wn in EN_ONLY:
            en.append(w)
        elif wn in ID_ONLY:
            idn.append(w)
        elif wn in AMBIGUOUS:
            amb.append(w)
        else:
            # hyphenated compounds: classify by parts if all agree
            parts = [p for p in wn.split("-") if p]
            if len(parts) > 1 and all(p in EN_ONLY for p in parts):
                en.append(w)
            elif len(parts) > 1 and all(p in ID_ONLY for p in parts):
                idn.append(w)
            else:
                unk.append(w)
    n_en, n_id, n_unk = len(en), len(idn), len(unk)
    strict = n_en / (n_en + n_id + n_unk) if (n_en + n_id + n_unk) else 0.0
    lenient = n_en / (n_en + n_id) if (n_en + n_id) else 0.0
    return {"en": n_en, "id": n_id, "unknown": n_unk, "ambiguous": len(amb),
            "strict": round(strict, 3), "lenient": round(lenient, 3),
            "unknown_words": sorted(set(unk)), "ambiguous_words": sorted(set(amb)),
            "english_words": sorted(set(en))}


def res(rule, status, details):
    return {"id": rule.get("id"), "type": rule.get("type"), "status": status,
            "description": rule.get("description", ""), "details": details,
            "source": rule.get("source", "")}


def check_rule(rule, text, profile):
    t = rule["type"]
    sev = rule.get("severity", "FAIL")
    body = body_text(text)
    if t == "required_term":
        term = rule["term"]
        cs = rule.get("case_sensitive", False)
        if (term in body) if cs else (term.lower() in body.lower()):
            if not cs and term not in body:
                return res(rule, "WARNING", f"'{term}' present but casing differs from brief")
            return res(rule, "PASS", f"found '{term}'")
        return res(rule, sev, f"missing required term '{term}'")
    if t == "required_any_literal":
        found = [k for k in rule["terms"] if (k in text if k.startswith("http") else k in body)]
        if found:
            return res(rule, "PASS", f"literal match: {found} (case-sensitive, hashtags ignored)")
        near = [k for k in rule["terms"] if not k.startswith("http") and k.lower() in body.lower()]
        extra = f" Casing differs for: {near}." if near else ""
        hint = [k for k in rule["terms"] if k.lower() in " ".join(HASHTAG_RE.findall(text)).lower().replace("#", "")]
        if hint:
            extra += f" Hashtag text does not count as the keyword ({hint})."
        return res(rule, sev, f"none of {rule['terms']} written literally in the post body.{extra}")
    if t == "max_term_count":
        n = len(re.findall(re.escape(rule["term"]), body, flags=re.IGNORECASE))
        if n > rule["max"]:
            return res(rule, "WARNING", f"'{rule['term']}' appears {n}x (max suggested {rule['max']})")
        return res(rule, "PASS", f"'{rule['term']}' appears {n}x")
    if t == "forbidden_regex":
        flags = re.IGNORECASE if "i" in rule.get("flags", "i") else 0
        m = re.search(rule["pattern"], text, flags)
        if m:
            return res(rule, sev, f"{rule.get('message', 'forbidden pattern')}: matched '{m.group(0)}'")
        return res(rule, "PASS", "no forbidden pattern found")
    if t == "required_mention":
        h = rule["handle"]
        if re.search(re.escape(h) + r"(?![\w.])", text, re.IGNORECASE):
            return res(rule, "PASS", f"{h} present")
        return res(rule, sev, f"missing mention {h}")
    if t == "max_hashtags":
        tags = HASHTAG_RE.findall(text)
        if len(tags) > rule["n"]:
            return res(rule, sev, f"{len(tags)} hashtags (max {rule['n']}): {tags}")
        return res(rule, "PASS", f"{len(tags)} hashtags (max {rule['n']})")
    if t == "allowed_hashtags":
        tags = HASHTAG_RE.findall(text)
        allowed = {a.lower() for a in rule["tags"]}
        bad = [x for x in tags if x.lower() not in allowed]
        wrong_case = [x for x in tags if x.lower() in allowed and x not in rule["tags"]]
        if bad or wrong_case:
            return res(rule, "WARNING", f"not in brief's list: {bad}; casing differs from brief: {wrong_case}")
        return res(rule, "PASS", f"hashtags {tags} match the brief's list")
    if t == "min_english_ratio":
        lr = language_ratio(text, profile.get("neutral_terms", []))
        thr = rule["threshold"]
        det = (f"strict {lr['strict']*100:.1f}% / lenient {lr['lenient']*100:.1f}% (need >= {thr*100:.0f}%); "
               f"en={lr['en']} id={lr['id']} unknown={lr['unknown']} ambiguous={lr['ambiguous']}; "
               f"unknown words: {lr['unknown_words']}; ambiguous: {lr['ambiguous_words']}")
        if lr["en"] + lr["id"] + lr["unknown"] == 0:
            return res(rule, sev, "no countable words")
        if lr["strict"] >= thr:
            return res(rule, "PASS", det)
        if lr["lenient"] >= thr:
            return res(rule, "WARNING", "passes only if unknown words are not Indonesian; " + det)
        return res(rule, sev, det)
    if t == "review_flag":
        m = re.search(rule["pattern"], text, re.IGNORECASE)
        if m:
            return res(rule, "WARNING", f"{rule.get('message', 'needs review')} (matched '{m.group(0)}')")
        return res(rule, "PASS", "nothing to review")
    if t == "manual_confirm":
        return {"id": rule["id"], "type": t, "status": "CONFIRM", "description": rule.get("description", ""),
                "details": "user confirmation required", "source": rule.get("source", "")}
    return res(rule, "WARNING", f"unknown rule type '{t}' (not checked)")


def validate(profile, text, visual_provided=False, confirmed=()):
    results = [check_rule(r, text, profile) for r in profile["rules"]]
    pending = [r for r in results if r["status"] == "CONFIRM" and r["id"] not in set(confirmed)]
    for r in results:
        if r["status"] == "CONFIRM" and r["id"] in set(confirmed):
            r["status"] = "CONFIRMED"
    checked = [r for r in results if r["status"] in ("PASS", "WARNING", "FAIL")]
    if any(r["status"] == "FAIL" for r in checked):
        text_status = "FAIL"
    elif any(r["status"] == "WARNING" for r in checked):
        text_status = "WARNING"
    else:
        text_status = "PASS"
    mode = profile.get("visual", {}).get("mode", "optional")
    if mode == "required":
        visual = "PROVIDED (user-confirmed)" if visual_provided else "NOT PROVIDED"
    elif mode == "not_needed":
        visual = "NOT REQUIRED"
    else:
        visual = "PROVIDED (optional)" if visual_provided else "OPTIONAL"
    reasons = []
    if text_status == "FAIL":
        reasons.append("text fails mandatory rule(s)")
    if text_status == "WARNING":
        reasons.append("text has warnings to review")
    if visual == "NOT PROVIDED":
        reasons.append("required visual not provided")
    if pending:
        reasons.append("pending confirmations: " + ", ".join(p["id"] for p in pending))
    ready = "READY" if (text_status == "PASS" and visual != "NOT PROVIDED" and not pending) else "NOT_READY"
    return {"campaign_id": profile["campaign_id"], "campaign": profile.get("name", ""),
            "text_status": text_status, "visual_status": visual, "readiness": ready,
            "not_ready_reasons": reasons, "results": results,
            "pending_confirmations": [p["id"] for p in pending]}


def claim_estimate(profile, views):
    c = profile["claim"]
    if views < c["min_views"]:
        return {"eligible": False, "estimate_rp": 0,
                "note": f"below minimum {c['min_views']} views; do not claim yet"}
    counted = min(views, c["max_views"])
    return {"eligible": True, "counted_views": counted,
            "estimate_rp": round(counted / 1000 * c["cpm"]),
            "formula": f"min(views,{c['max_views']})/1000 x Rp{c['cpm']}",
            "note": "estimate only; brief does not state how views above max are treated (assumed capped); no promise of approval or payment"}


def to_md(rep):
    out = [f"**Campaign:** {rep['campaign']} (`{rep['campaign_id']}`)",
           f"**Text:** {rep['text_status']} | **Visual:** {rep['visual_status']} | **Readiness:** {rep['readiness']}"]
    if rep["not_ready_reasons"]:
        out.append("Reasons: " + "; ".join(rep["not_ready_reasons"]))
    out += ["", "| ID | Rule | Status | Details |", "|---|---|---|---|"]
    for r in rep["results"]:
        out.append(f"| {r['id']} | {r['description']} | {r['status']} | {r['details']} |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", required=True)
    ap.add_argument("--text")
    ap.add_argument("--text-file")
    ap.add_argument("--visual-provided", action="store_true")
    ap.add_argument("--confirmed", default="")
    ap.add_argument("--format", choices=["json", "md"], default="md")
    ap.add_argument("--views", type=int)
    a = ap.parse_args()
    profile = json.load(open(a.profile, encoding="utf-8"))
    if a.views is not None:
        print(json.dumps(claim_estimate(profile, a.views), indent=2, ensure_ascii=False))
        if not (a.text or a.text_file):
            return
    text = a.text if a.text is not None else open(a.text_file, encoding="utf-8").read().strip()
    rep = validate(profile, text, a.visual_provided, [c for c in a.confirmed.split(",") if c])
    print(json.dumps(rep, indent=2, ensure_ascii=False) if a.format == "json" else to_md(rep))


if __name__ == "__main__":
    main()
