#!/usr/bin/env python3
"""Masai Jordans v2 — max-10 bucket only, weightage-free eval scores.

Offline: raw final-offline score (best attempt if several).
Online: average of module evals that happened (best attempt per module, then mean).
Capstone: raw capstone score (best if several).

Rubric: Exclusive_Club_Final_Report.md. Students without a Metabase
final-offline score are not eligible. Eval pillars use /10 bands
(<90% / 90–95% / ≥95%).
"""

from __future__ import annotations

import csv
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR))
from batch_domain_and_skills import infer_skill, load_batch_to_domain  # noqa: E402

DUMP = DIR / "query_result_2026-11-02T09_27_24.446969Z.csv"
MB_EVALS = Path("/tmp/v2_mb_evals.json")
RAW_SCORES = DIR / "masai_raw_eval_scores.csv"
OUTPUT = DIR / "filteredstudentsoutof10.csv"

SCALE = 10.0


def parse_num(val) -> float | None:
    if val is None:
        return None
    if isinstance(val, float) and math.isnan(val):
        return None
    s = str(val).strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def num_or_zero(val) -> float:
    v = parse_num(val)
    return 0.0 if v is None else v


def to_int(val) -> int | None:
    n = parse_num(val)
    if n is None:
        return None
    return int(n)


def tier_assignment_pct(pct: float) -> float:
    if pct < 90:
        return 0.0
    if pct < 95:
        return 1.0
    return 2.0


def tier_duration_pct(pct: float) -> float:
    if pct < 70:
        return 0.0
    if pct < 80:
        return 0.25
    return 0.5


def tier_pct_1pt(pct: float) -> float:
    if pct < 90:
        return 0.0
    if pct < 95:
        return 0.5
    return 1.0


def tier_pct_2pt(pct: float) -> float:
    if pct < 90:
        return 0.0
    if pct < 95:
        return 1.0
    return 2.0


def norm_pct(score: float, scale: float) -> float:
    if scale <= 0:
        return 0.0
    return max(0.0, min(100.0, (score / scale) * 100.0))


def score_main(live: float | None, agg: float | None) -> float:
    agg_v = 0.0 if agg is None else agg
    live_v = 0.0 if live is None else live
    base = 0.0
    if agg_v > 90 and agg_v < 95:
        base = 0.5
    elif agg_v >= 95:
        base = 1.0
    bonus = 0.0
    if agg_v > 90 and agg_v > 0 and (live_v / agg_v) >= 0.70:
        bonus = 1.0
    return min(2.0, base + bonus)


def optional_track_agg(row, agg_col: str, live_col: str, rec_col: str) -> tuple[float, float]:
    agg = parse_num(row.get(agg_col))
    live = parse_num(row.get(live_col))
    rec = parse_num(row.get(rec_col))
    if agg is not None:
        return agg, 0.0 if live is None else live
    if live is None and rec is None:
        return 0.0, 0.0
    live_v = num_or_zero(live)
    rec_v = num_or_zero(rec)
    return min(100.0, live_v + rec_v), live_v


def optional_agg(row) -> tuple[float, float]:
    agg_ta, live_ta = optional_track_agg(
        row, "agg_attendance_pct_ta", "live_attendance_pct_ta", "rec_attendance_pct_ta"
    )
    agg_other, live_other = optional_track_agg(
        row,
        "agg_attendance_pct_other",
        "live_attendance_pct_other",
        "rec_attendance_pct_other",
    )
    return min(100.0, agg_ta + agg_other), live_ta + live_other


def score_optional(row) -> float:
    agg, live = optional_agg(row)
    base = 0.0
    if agg >= 90 and agg < 95:
        base = 0.5
    elif agg >= 95:
        base = 1.0
    if base < 1.0 and agg > 90 and agg > 0 and (live / agg) >= 0.70:
        return 1.0
    return base


def score_tickets(row) -> float:
    total = num_or_zero(row.get("tkt_total"))
    eval_t = num_or_zero(row.get("tkt_evaluation_exams"))
    course_t = num_or_zero(row.get("tkt_program_course"))
    marks = 0.0
    if total >= 10:
        marks += 0.25
    if total > 0 and ((eval_t + course_t) / total) >= 0.30:
        marks += 0.25
    return marks


def optional_sessions_recorded(row) -> bool:
    cols = (
        "agg_attendance_pct_ta",
        "live_attendance_pct_ta",
        "rec_attendance_pct_ta",
        "agg_attendance_pct_other",
        "live_attendance_pct_other",
        "rec_attendance_pct_other",
    )
    return any(parse_num(row.get(c)) is not None for c in cols)


def is_eligible_common(row) -> bool:
    if parse_num(row.get("agg_attendance_pct_main")) is None:
        return False
    if parse_num(row.get("live_attendance_pct_main")) is None:
        return False
    if not optional_sessions_recorded(row):
        return False
    if parse_num(row.get("assignment_submission_pct")) is None:
        return False
    if parse_num(row.get("duration_spent_pct_eval")) is None:
        return False
    return True


def module_key(title: str) -> str:
    t = (title or "").lower()
    t = re.sub(r"\(.*?attempt.*?\)", "", t)
    t = re.sub(r"\(.*?slot.*?\)", "", t)
    t = re.sub(r"attempt\s*-?\s*\d+", "", t)
    t = re.sub(r"slot\s*-?\s*\d+", "", t)
    t = re.sub(r"\bre-?attempt\b", "", t)
    t = re.sub(r"\bonline\b", "", t)
    t = re.sub(r"\bmodue\b", "module", t)
    # "Eval 3 | Attempt 1" is module 3 attempt 1
    m = re.search(r"\beval(?:uation)?\s*(\d+)\b", t)
    if m and "module" not in t:
        t = f"module {m.group(1)} evaluation"
    t = re.sub(r"[\-|:]+", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def classify(row: dict) -> str:
    cat = str(row.get("category") or "")
    title = str(row.get("title") or "")
    plat = str(row.get("platform") or "")
    cl = cat.lower()
    tl = title.lower()
    if cl == "final-offline":
        return "offline"
    if cl == "capstone" or cl == "capstone-project" or "capstone" in tl:
        return "capstone"
    if cl in ("demo-evaluation", "mock-evaluation"):
        return "skip"
    if cl in ("final-online",):
        return "skip"
    if cl in ("graded-evaluation", "graded-assignment") and plat == "Assessment Platform":
        return "online"
    return "skip"


def aggregate_metabase(evals: list[dict]) -> dict[tuple[int, int], dict]:
    """(user_id, batch_id) -> raw offline / online avg / capstone."""
    grouped: dict[tuple[int, int], dict] = {}
    for e in evals:
        uid = to_int(e.get("user_id"))
        bid = to_int(e.get("batch_id"))
        if uid is None or bid is None:
            continue
        kind = classify(e)
        if kind == "skip":
            continue
        score = parse_num(e.get("score"))
        if score is None:
            continue
        rec = grouped.setdefault(
            (uid, bid),
            {"offline": [], "online": defaultdict(list), "capstone": []},
        )
        if kind == "offline":
            rec["offline"].append(score)
        elif kind == "capstone":
            rec["capstone"].append(score)
        else:
            rec["online"][module_key(str(e.get("title") or ""))].append(score)

    out: dict[tuple[int, int], dict] = {}
    for key, rec in grouped.items():
        off = rec["offline"]
        caps = rec["capstone"]
        module_bests = []
        for _k, attempts in rec["online"].items():
            if attempts:
                module_bests.append(max(attempts))
        online_avg = (sum(module_bests) / len(module_bests)) if module_bests else None
        out[key] = {
            "offline_eval_score": max(off) if off else None,
            "n_offline_evals": len(off),
            "online_eval_score": None if online_avg is None else round(online_avg, 4),
            "n_online_evals": len(module_bests),
            "capstone_score": max(caps) if caps else None,
            "n_capstone": len(caps),
        }
    return out


def score_row_max10(row: dict, raw: dict) -> dict:
    s_main = score_main(
        parse_num(row.get("live_attendance_pct_main")),
        parse_num(row.get("agg_attendance_pct_main")),
    )
    s_opt = score_optional(row)
    opt_agg, opt_live = optional_agg(row)
    s_asg = tier_assignment_pct(num_or_zero(row.get("assignment_submission_pct")))
    s_dur = tier_duration_pct(num_or_zero(row.get("duration_spent_pct_eval")))

    off_raw = raw.get("offline_eval_score")
    s_off = 0.0 if off_raw is None else tier_pct_2pt(norm_pct(off_raw, SCALE))

    on_raw = raw.get("online_eval_score")
    s_on = 0.0 if on_raw is None else tier_pct_1pt(norm_pct(on_raw, SCALE))

    cap_raw = raw.get("capstone_score")
    s_cap = 0.0 if cap_raw is None else tier_pct_1pt(norm_pct(cap_raw, SCALE))

    s_tkt = score_tickets(row)
    max_total = 10.0
    total = round(sum([s_main, s_opt, s_asg, s_off, s_dur, s_on, s_cap, s_tkt]), 4)
    pct = round(total / max_total * 100, 4)
    return {
        "score_main_session": s_main,
        "score_optional_sessions": s_opt,
        "optional_agg_combined_pct": round(opt_agg, 4),
        "optional_live_combined_pct": round(opt_live, 4),
        "score_assignment": s_asg,
        "score_offline_eval": s_off,
        "score_eval_duration": s_dur,
        "score_online_eval": s_on,
        "score_capstone": s_cap,
        "score_tickets": s_tkt,
        "total_score": total,
        "max_applicable_score": max_total,
        "score_pct_of_max": pct,
        "scoring_tier": "max_10_offline",
        "batch_has_offline_eval": True,
        "batch_has_capstone": cap_raw is not None,
        "eligible_full_10_rubric": True,
        "primary_shortlist_ge_80pct": pct >= 80.0,
        "extended_shortlist_ge_60pct": pct >= 60.0,
        "offline_eval_score": off_raw,
        "online_eval_score": on_raw,
        "capstone_score": cap_raw,
        "n_offline_evals": raw.get("n_offline_evals") or 0,
        "n_online_evals": raw.get("n_online_evals") or 0,
        "n_capstone": raw.get("n_capstone") or 0,
    }


OUTPUT_COLS = [
    "selection_rank",
    "batch_name",
    "skills",
    "student_code",
    "name",
    "email",
    "linkedin_profile",
    "resume_link",
    "score_pct_of_max",
    "total_score",
    "max_applicable_score",
    "user_id",
    "domain",
    "batch_id",
    "scoring_tier",
    "score_main_session",
    "score_optional_sessions",
    "optional_agg_combined_pct",
    "optional_live_combined_pct",
    "score_assignment",
    "score_offline_eval",
    "score_eval_duration",
    "score_online_eval",
    "score_capstone",
    "score_tickets",
    "batch_has_offline_eval",
    "batch_has_capstone",
    "eligible_full_10_rubric",
    "primary_shortlist_ge_80pct",
    "extended_shortlist_ge_60pct",
    "agg_attendance_pct_main",
    "live_attendance_pct_main",
    "agg_attendance_pct_ta",
    "live_attendance_pct_ta",
    "rec_attendance_pct_ta",
    "agg_attendance_pct_other",
    "live_attendance_pct_other",
    "rec_attendance_pct_other",
    "assignment_submission_pct",
    "duration_spent_pct_eval",
    "offline_eval_score",
    "n_offline_evals",
    "online_eval_score",
    "n_online_evals",
    "capstone_score",
    "n_capstone",
    "tkt_total",
    "tkt_evaluation_exams",
    "tkt_program_course",
]


def load_raw_map() -> dict[tuple[int, int], dict]:
    if MB_EVALS.exists():
        print(f"Loading Metabase evals from {MB_EVALS}")
        evals = json.loads(MB_EVALS.read_text())
        return aggregate_metabase(evals)
    if RAW_SCORES.exists():
        print(f"Loading cached raw scores from {RAW_SCORES}")
        out: dict[tuple[int, int], dict] = {}
        with RAW_SCORES.open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                uid, bid = to_int(row["user_id"]), to_int(row["batch_id"])
                if uid is None or bid is None:
                    continue
                out[(uid, bid)] = {
                    "offline_eval_score": parse_num(row["offline_eval_score"]),
                    "n_offline_evals": int(num_or_zero(row["n_offline_evals"])),
                    "online_eval_score": parse_num(row["online_eval_score"]),
                    "n_online_evals": int(num_or_zero(row["n_online_evals"])),
                    "capstone_score": parse_num(row["capstone_score"]),
                    "n_capstone": int(num_or_zero(row["n_capstone"])),
                }
        return out
    raise FileNotFoundError(f"Need {MB_EVALS} or {RAW_SCORES}")


def main() -> None:
    raw_map = load_raw_map()
    print(f"Aggregated (user, batch) keys with any eval: {len(raw_map)}")
    n_off = sum(1 for v in raw_map.values() if v["offline_eval_score"] is not None)
    print(f"Keys with true final-offline: {n_off}")

    with RAW_SCORES.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "user_id",
                "batch_id",
                "offline_eval_score",
                "n_offline_evals",
                "online_eval_score",
                "n_online_evals",
                "capstone_score",
                "n_capstone",
            ],
        )
        w.writeheader()
        for (uid, bid), rec in sorted(raw_map.items()):
            w.writerow({"user_id": uid, "batch_id": bid, **rec})
    print(f"Wrote {RAW_SCORES}")

    domain_map = load_batch_to_domain()
    scored: list[dict] = []
    n_dump = 0
    n_common = 0
    with DUMP.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            n_dump += 1
            uid = to_int(row.get("user_id"))
            bid = to_int(row.get("batch_id"))
            if uid is None or bid is None:
                continue
            raw = raw_map.get((uid, bid))
            if not raw or raw.get("offline_eval_score") is None:
                continue
            if not is_eligible_common(row):
                continue
            n_common += 1
            marks = score_row_max10(row, raw)
            batch_name = row.get("batch_name") or ""
            scored.append(
                {
                    **row,
                    **marks,
                    "user_id": uid,
                    "batch_id": bid,
                    "skills": infer_skill(batch_name) or "",
                    "domain": domain_map.get(batch_name, ""),
                    "linkedin_profile": row.get("linkedin_profile") or "",
                    "resume_link": row.get("resume_link") or "",
                }
            )

    print(f"Dump rows {n_dump}; eligible max-10 enrollments {len(scored)} (common+offline {n_common})")

    best: dict[int, dict] = {}
    for rec in scored:
        uid = rec["user_id"]
        prev = best.get(uid)
        key = (rec["score_pct_of_max"], rec["total_score"])
        if prev is None or key > (prev["score_pct_of_max"], prev["total_score"]):
            best[uid] = rec

    ranked = sorted(
        best.values(),
        key=lambda r: (r["score_pct_of_max"], r["total_score"]),
        reverse=True,
    )
    for i, rec in enumerate(ranked, start=1):
        rec["selection_rank"] = i

    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=OUTPUT_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(ranked)

    ge80 = sum(1 for r in ranked if r["score_pct_of_max"] >= 80)
    ge60 = sum(1 for r in ranked if r["score_pct_of_max"] >= 60)
    ge50 = sum(1 for r in ranked if r["score_pct_of_max"] >= 50)
    print(f"Wrote {OUTPUT} ({len(ranked)} users)")
    print(f">=80%: {ge80}  >=60%: {ge60}  >=50%: {ge50}")
    if ranked:
        top = ranked[0]
        print(
            f"Top: #{top['selection_rank']} {top.get('name')} "
            f"total={top['total_score']} off={top['offline_eval_score']} "
            f"on={top['online_eval_score']} cap={top['capstone_score']}"
        )


if __name__ == "__main__":
    main()
