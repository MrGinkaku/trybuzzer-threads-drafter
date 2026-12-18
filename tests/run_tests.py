#!/usr/bin/env python3
"""Executable test cases TEST 1-6 (+ claim math). Run: python tests/run_tests.py"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from validate_post import validate, claim_estimate, language_ratio  # noqa: E402

def prof(n):
    return json.load(open(os.path.join(ROOT, "examples", f"{n}-campaign.profile.json"), encoding="utf-8"))

FRIDAY, SPIN, MARL = prof("friday"), prof("spinjam"), prof("marlowe")

F_GOOD = ("Jujur penasaran deh: kalian lebih prefer pasangan satu kampus, atau beda kampus aja? "
          "Fridaysocialapp ada university filter, and I keep wondering, is it too picky or just smart filtering? "
          "Menurut gue it depends sih, tapi curious banget sama your take.")
S_GOOD = ("pinjaman itu bukan musuh, sebenernya. yang bikin beda itu tujuannya: produktif kalau ada nilai baliknya, "
          "konsumtif kalau habis dipakai doang. nonton podcast Suara Berkelas bikin gue mikir ulang soal ini. "
          "kalian biasanya mikir apa sebelum minjem?\n\n#SuaraBerkelas #SPinjam #JelasTanpaJebakan")
M_GOOD = ("Top 1 kawasan Gading Serpong yang paling pengen gue tinggalin tuh The Springs. Hijau, banyak pohon, suasananya beda. "
          "Ada Cluster Marlowe juga yang masih bisa dilirik buat yang mau pindah ke sana. "
          "Kalian team hijau atau team deket pusat keramaian?")

results = []
def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail and not cond else ""))

def st(rep, rid):
    return next(r["status"] for r in rep["results"] if r["id"] == rid)

ALL_F = [r["id"] for r in FRIDAY["rules"] if r["type"] == "manual_confirm"]
ALL_S = [r["id"] for r in SPIN["rules"] if r["type"] == "manual_confirm"]
ALL_M = [r["id"] for r in MARL["rules"] if r["type"] == "manual_confirm"]

# TEST 1 Friday
r = validate(FRIDAY, F_GOOD)
check("T1 brand name present", st(r, "F-01") == "PASS")
check("T1 no brand tagging", st(r, "F-02") == "PASS")
check("T1 english ratio >= 30% (strict)", st(r, "F-03") == "PASS", json.dumps(language_ratio(F_GOOD, FRIDAY["neutral_terms"]), ensure_ascii=False))
check("T1 hashtag count within limit", st(r, "F-04") == "PASS")
check("T1 visual requirement detected", r["visual_status"] == "NOT PROVIDED")
check("T1 eligibility shown as pending confirmation", "F-10" in r["pending_confirmations"])
check("T1 text status PASS", r["text_status"] == "PASS", r["text_status"])

# TEST 2 SPinjam
r = validate(SPIN, S_GOOD)
check("T2 mandatory keyword literal lowercase", st(r, "S-01") == "PASS")
check("T2 hashtags match brief list", st(r, "S-03") == "PASS")
check("T2 no financial push/claims", st(r, "S-05") == "PASS")
check("T2 topic selection is a user confirmation", "S-10" in r["pending_confirmations"])
check("T2 visual optional", r["visual_status"] == "OPTIONAL")
r_hash = validate(SPIN, "Pinjaman itu alat, bukan musuh. #SPinjam #Podcast")
check("T2 capital 'Pinjaman' and #SPinjam do NOT satisfy keyword", st(r_hash, "S-01") == "FAIL")
r_num = validate(SPIN, "pinjaman sehat: cicilan maksimal 30% dari pendapatan. #SuaraBerkelas")
check("T2 numeric claim flagged for timestamp check", st(r_num, "S-04") == "WARNING")
check("T2 timestamp in post flagged", st(validate(SPIN, "pinjaman, lihat menit 99:99"), "S-06") == "WARNING")

# TEST 3 isolation
rf = validate(FRIDAY, S_GOOD); rs = validate(SPIN, F_GOOD); rm = validate(MARL, F_GOOD)
check("T3 report carries own campaign id", rf["campaign_id"] == "friday" and rs["campaign_id"] == "spinjam")
check("T3 friday run has no SPinjam rule ids", all(x["id"].startswith("F-") for x in rf["results"]))
check("T3 spinjam run has no Friday rule ids", all(x["id"].startswith("S-") for x in rs["results"]))
check("T3 SPinjam post fails Friday rules (brand missing)", st(rf, "F-01") == "FAIL")
check("T3 Friday post fails SPinjam keyword rule", st(rs, "S-01") == "FAIL")
check("T3 Marlowe has no English-ratio rule", all(x["type"] != "min_english_ratio" for x in rm["results"]))
check("T3 Marlowe visual not required (Friday required)", rm["visual_status"] == "NOT REQUIRED" and validate(FRIDAY, F_GOOD)["visual_status"] == "NOT PROVIDED")

# TEST 4 invalid content
bad = "@Fridaysocialapp wajib coba banget!! solusi terbaik buat cari jodoh #a #b #c #d #e #f"
r = validate(FRIDAY, bad)
check("T4 invalid post is FAIL", r["text_status"] == "FAIL")
check("T4 tagging violation caught", st(r, "F-02") == "FAIL")
check("T4 hashtag overflow caught", st(r, "F-04") == "FAIL")
check("T4 english ratio fail caught", st(r, "F-03") in ("FAIL", "WARNING"))
check("T4 never READY", r["readiness"] == "NOT_READY")
check("T4 violations explained", all(x["details"] for x in r["results"] if x["status"] == "FAIL"))
r = validate(SPIN, "yuk pinjam aja, dijamin cair! pinjaman gampang. #SPinjam")
check("T4 SPinjam pushing borrowing = FAIL", st(r, "S-05") == "FAIL")
r = validate(MARL, "The Springs lebih murah dari BSD, Marlowe 3 lantai DP ringan, hubungi kami")
check("T4 Marlowe comparison FAIL", st(r, "M-04") == "FAIL")
check("T4 Marlowe brochure/number/house flags", st(r, "M-08") == "WARNING" and st(r, "M-06") == "WARNING" and st(r, "M-07") == "WARNING")

# TEST 5 quick polish
shorter = "Satu kampus atau beda kampus? Fridaysocialapp punya university filter, is it too picky or just smart? Curious banget your take."
r0, r1 = validate(FRIDAY, F_GOOD), validate(FRIDAY, shorter)
check("T5 polish keeps campaign context", r1["campaign_id"] == "friday")
check("T5 brand term still present after shorter", st(r1, "F-01") == "PASS")
check("T5 language ratio rechecked (different numbers)", language_ratio(F_GOOD, FRIDAY["neutral_terms"]) != language_ratio(shorter, FRIDAY["neutral_terms"]))
check("T5 status recalculated", r1["text_status"] in ("PASS", "WARNING", "FAIL"))
broken = "Satu kampus atau beda kampus? Ada filter universitas, menurut kalian terlalu pilih-pilih atau pintar?"
check("T5 polish that drops brand/English is caught", validate(FRIDAY, broken)["text_status"] == "FAIL")
spin_short = "pinjaman itu alat. tujuannya yang menentukan. #SPinjam"
check("T5 SPinjam shorter keeps keyword", st(validate(SPIN, spin_short), "S-01") == "PASS")

# TEST 6 missing visual
r = validate(FRIDAY, F_GOOD)
check("T6 text PASS but visual NOT PROVIDED reported separately", r["text_status"] == "PASS" and r["visual_status"] == "NOT PROVIDED")
check("T6 not falsely READY", r["readiness"] == "NOT_READY" and "required visual not provided" in r["not_ready_reasons"])
r = validate(FRIDAY, F_GOOD, visual_provided=True)
check("T6 still NOT_READY while confirmations pending", r["readiness"] == "NOT_READY")
r = validate(FRIDAY, F_GOOD, visual_provided=True, confirmed=ALL_F)
check("T6 READY only with visual + all confirmations", r["readiness"] == "READY", str(r["not_ready_reasons"]))
r = validate(MARL, M_GOOD, confirmed=ALL_M)
check("T6 Marlowe (no visual needed) can be READY", st(r, "M-01") == "PASS" and st(r, "M-02") == "PASS" and r["readiness"] == "READY", json.dumps(r["not_ready_reasons"]))
r = validate(SPIN, S_GOOD, confirmed=ALL_S)
check("T6 SPinjam (optional visual) can be READY", r["readiness"] == "READY", json.dumps(r["not_ready_reasons"]))

# Claim math
check("CLAIM friday 2,000 views not eligible", claim_estimate(FRIDAY, 2000)["eligible"] is False)
check("CLAIM friday 10,000 views = Rp60,000", claim_estimate(FRIDAY, 10000)["estimate_rp"] == 60000)
check("CLAIM friday 300,000 views capped = Rp1,200,000", claim_estimate(FRIDAY, 300000)["estimate_rp"] == 1200000)
check("CLAIM spinjam 20,000 views = Rp100,000", claim_estimate(SPIN, 20000)["estimate_rp"] == 100000)
check("CLAIM marlowe min 5,000", claim_estimate(MARL, 4999)["eligible"] is False and claim_estimate(MARL, 5000)["estimate_rp"] == 25000)

# Marlowe conflict never silently resolved
m = validate(MARL, M_GOOD)
check("MARLOWE mention conflict surfaced as pending", "M-10" in m["pending_confirmations"])

passed = sum(1 for _, ok, _ in results if ok)
print(f"\n{passed}/{len(results)} passed")
with open(os.path.join(ROOT, "tests", "test-results.md"), "w", encoding="utf-8") as f:
    f.write(f"# Test results\n\n{passed}/{len(results)} checks passed.\n\n| Check | Result |\n|---|---|\n")
    for n, ok, _ in results:
        f.write(f"| {n} | {'PASS' if ok else 'FAIL'} |\n")
sys.exit(0 if passed == len(results) else 1)
