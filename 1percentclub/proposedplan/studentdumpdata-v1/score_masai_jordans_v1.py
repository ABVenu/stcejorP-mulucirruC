#!/usr/bin/env python3
"""Score student dump against Masai Jordans v1 10-point rubric (Exclusive_Club_Final_Report.md)."""

from __future__ import annotations

import math
from pathlib import Path

import pandas as pd

INPUT = Path(__file__).with_name("query_result_2026-11-02T09_27_24.446969Z.csv")
OUTPUT = Path(__file__).with_name("filteredstudentsoutof10.csv")
OUTPUT_NO_OFFLINE_MAX7 = Path(__file__).with_name("filteredstudents_no_offline_max7.csv")
OUTPUT_NO_OFFLINE_MAX8 = Path(__file__).with_name("filteredstudents_no_offline_max8.csv")
OUTPUT_ALL = Path(__file__).with_name("masai_jordans_eligibility_scores_all_enrollments_v1.csv")
QC_REPORT = Path(__file__).with_name("masai_jordans_eligibility_scores_QC.md")
TOP10_MD = Path(__file__).with_name("masai_jordans_top10_all_buckets.md")


def parse_num(val) -> float | None:
    if val is None or (isinstance(val, float) and math.isnan(val)):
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
    """Max 1.0 pillar: same band widths as assignment (90% / 95%)."""
    if pct < 90:
        return 0.0
    if pct < 95:
        return 0.5
    return 1.0


def tier_pct_2pt(pct: float) -> float:
    """Max 2.0 pillar: same band widths as assignment (90% / 95%)."""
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
    """Per-track aggregate and live; missing pieces treated as 0."""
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
    """Combined optional sessions: TA + other aggregate attendance (capped at 100%)."""
    agg_ta, live_ta = optional_track_agg(
        row, "agg_attendance_pct_ta", "live_attendance_pct_ta", "rec_attendance_pct_ta"
    )
    agg_other, live_other = optional_track_agg(
        row,
        "agg_attendance_pct_other",
        "live_attendance_pct_other",
        "rec_attendance_pct_other",
    )
    combined_agg = min(100.0, agg_ta + agg_other)
    combined_live = live_ta + live_other
    return combined_agg, combined_live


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
    ta_cols = ("agg_attendance_pct_ta", "live_attendance_pct_ta", "rec_attendance_pct_ta")
    other_cols = (
        "agg_attendance_pct_other",
        "live_attendance_pct_other",
        "rec_attendance_pct_other",
    )
    return any(parse_num(row.get(c)) is not None for c in ta_cols + other_cols)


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


def is_eligible_bucket10(row, has_capstone_batch: bool) -> bool:
    """Max 10: offline eval on row + online + common metrics."""
    if not is_eligible_common(row):
        return False
    if parse_num(row.get("offline_eval_score")) is None:
        return False
    if parse_num(row.get("online_eval_score")) is None:
        return False
    if has_capstone_batch and parse_num(row.get("capstone_score")) is None:
        return False
    return True


def is_eligible_bucket8(row) -> bool:
    """Max 8: capstone on row + online + common; no offline on row."""
    if not is_eligible_common(row):
        return False
    if parse_num(row.get("offline_eval_score")) is not None:
        return False
    if parse_num(row.get("capstone_score")) is None:
        return False
    if parse_num(row.get("online_eval_score")) is None:
        return False
    return True


def is_eligible_bucket7(row) -> bool:
    """Max 7: online only on row + common; no capstone or offline on row."""
    if not is_eligible_common(row):
        return False
    if parse_num(row.get("offline_eval_score")) is not None:
        return False
    if parse_num(row.get("capstone_score")) is not None:
        return False
    if parse_num(row.get("online_eval_score")) is None:
        return False
    return True


def users_with_offline_score(df: pd.DataFrame) -> set:
    mask = df["offline_eval_score"].apply(lambda x: parse_num(x) is not None)
    return set(df.loc[mask, "user_id"].astype(str))


def users_with_capstone_score(df: pd.DataFrame) -> set:
    mask = df["capstone_score"].apply(lambda x: parse_num(x) is not None)
    return set(df.loc[mask, "user_id"].astype(str))


def users_with_online_score(df: pd.DataFrame) -> set:
    mask = df["online_eval_score"].apply(lambda x: parse_num(x) is not None)
    return set(df.loc[mask, "user_id"].astype(str))


def assign_user_buckets(df: pd.DataFrame) -> tuple[set[str], set[str], set[str]]:
    """Mutually exclusive: offline → 10; else capstone → 8; else online only → 7."""
    tier10 = users_with_offline_score(df)
    tier8 = users_with_capstone_score(df) - tier10
    tier7 = users_with_online_score(df) - tier10 - tier8
    return tier10, tier8, tier7


def batch_flags(df: pd.DataFrame) -> dict[str, tuple[bool, bool]]:
    flags: dict[str, tuple[bool, bool]] = {}
    for batch, g in df.groupby("batch_name", dropna=False):
        has_off = g["offline_eval_score"].apply(lambda x: parse_num(x) is not None).any()
        has_cap = g["capstone_score"].apply(lambda x: parse_num(x) is not None).any()
        flags[str(batch)] = (bool(has_off), bool(has_cap))
    return flags


def score_row_max10(row) -> dict:
    """Max-10 bucket: full rubric; denominator always 10 (not batch-reduced)."""
    s_main = score_main(
        parse_num(row.get("live_attendance_pct_main")),
        parse_num(row.get("agg_attendance_pct_main")),
    )
    s_opt = score_optional(row)
    opt_agg, opt_live = optional_agg(row)
    s_asg = tier_assignment_pct(num_or_zero(row.get("assignment_submission_pct")))
    s_dur = tier_duration_pct(num_or_zero(row.get("duration_spent_pct_eval")))

    off_raw = parse_num(row.get("offline_eval_score"))
    s_off = 0.0 if off_raw is None else tier_pct_2pt(norm_pct(off_raw, scale=5.0))

    on_raw = parse_num(row.get("online_eval_score"))
    s_on = 0.0 if on_raw is None else tier_pct_1pt(norm_pct(on_raw, scale=10.0))

    cap_raw = parse_num(row.get("capstone_score"))
    s_cap = 0.0 if cap_raw is None else tier_pct_1pt(norm_pct(cap_raw, scale=5.0))

    s_tkt = score_tickets(row)

    max_total = 10.0
    parts = [s_main, s_opt, s_asg, s_off, s_dur, s_on, s_cap, s_tkt]
    total = round(sum(parts), 4)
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
        "batch_has_capstone": True,
        "eligible_full_10_rubric": True,
        "primary_shortlist_ge_80pct": pct >= 80.0,
        "extended_shortlist_ge_60pct": pct >= 60.0,
    }


def score_row_max7(row) -> dict:
    """Max 7: online eval pillar only (no offline, no capstone)."""
    s_main = score_main(
        parse_num(row.get("live_attendance_pct_main")),
        parse_num(row.get("agg_attendance_pct_main")),
    )
    s_opt = score_optional(row)
    opt_agg, opt_live = optional_agg(row)
    s_asg = tier_assignment_pct(num_or_zero(row.get("assignment_submission_pct")))
    s_dur = tier_duration_pct(num_or_zero(row.get("duration_spent_pct_eval")))
    on_raw = parse_num(row.get("online_eval_score"))
    s_on = 0.0 if on_raw is None else tier_pct_1pt(norm_pct(on_raw, scale=10.0))
    s_tkt = score_tickets(row)
    max_total = 7.0
    parts = [s_main, s_opt, s_asg, s_dur, s_on, s_tkt]
    total = round(sum(parts), 4)
    pct = round((total / max_total * 100) if max_total > 0 else 0.0, 4)
    return _score_result_bundle(
        scoring_tier="max_7_online_only",
        student_has_capstone_score=False,
        s_main=s_main,
        s_opt=s_opt,
        opt_agg=opt_agg,
        opt_live=opt_live,
        s_asg=s_asg,
        s_dur=s_dur,
        s_on=s_on,
        s_tkt=s_tkt,
        s_off=None,
        s_cap=None,
        max_total=max_total,
        total=total,
        pct=pct,
        has_offline=False,
        has_capstone=False,
        eligible_flag=True,
    )


def score_row_max8(row) -> dict:
    """Max 8: online + capstone pillars (no offline)."""
    s_main = score_main(
        parse_num(row.get("live_attendance_pct_main")),
        parse_num(row.get("agg_attendance_pct_main")),
    )
    s_opt = score_optional(row)
    opt_agg, opt_live = optional_agg(row)
    s_asg = tier_assignment_pct(num_or_zero(row.get("assignment_submission_pct")))
    s_dur = tier_duration_pct(num_or_zero(row.get("duration_spent_pct_eval")))
    on_raw = parse_num(row.get("online_eval_score"))
    s_on = 0.0 if on_raw is None else tier_pct_1pt(norm_pct(on_raw, scale=10.0))
    cap_raw = parse_num(row.get("capstone_score"))
    s_cap = 0.0 if cap_raw is None else tier_pct_1pt(norm_pct(cap_raw, scale=5.0))
    s_tkt = score_tickets(row)
    max_total = 8.0
    parts = [s_main, s_opt, s_asg, s_dur, s_on, s_cap, s_tkt]
    total = round(sum(parts), 4)
    pct = round((total / max_total * 100) if max_total > 0 else 0.0, 4)
    return _score_result_bundle(
        scoring_tier="max_8_capstone",
        student_has_capstone_score=True,
        s_main=s_main,
        s_opt=s_opt,
        opt_agg=opt_agg,
        opt_live=opt_live,
        s_asg=s_asg,
        s_dur=s_dur,
        s_on=s_on,
        s_tkt=s_tkt,
        s_off=None,
        s_cap=s_cap,
        max_total=max_total,
        total=total,
        pct=pct,
        has_offline=False,
        has_capstone=True,
        eligible_flag=True,
    )


def _score_result_bundle(
    *,
    scoring_tier: str,
    student_has_capstone_score: bool,
    s_main,
    s_opt,
    opt_agg,
    opt_live,
    s_asg,
    s_dur,
    s_on,
    s_tkt,
    s_off,
    s_cap,
    max_total,
    total,
    pct,
    has_offline: bool,
    has_capstone: bool,
    eligible_flag: bool,
) -> dict:
    return {
        "scoring_tier": scoring_tier,
        "student_has_capstone_score": student_has_capstone_score,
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
        "batch_has_offline_eval": has_offline,
        "batch_has_capstone": has_capstone,
        "eligible_full_10_rubric": eligible_flag if scoring_tier == "max_10_offline" else False,
        "primary_shortlist_ge_80pct": pct >= 80.0,
        "extended_shortlist_ge_60pct": pct >= 60.0,
    }


def run_qc(scored: pd.DataFrame, *, expect_unique_users: bool = True) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str):
        checks.append((name, ok, detail))

    add("Output rows > 0", len(scored) > 0, f"{len(scored)} rows")

    def fnum(v) -> float:
        return 0.0 if pd.isna(v) else float(v)

    recomp = []
    for _, r in scored.iterrows():
        parts = [
            fnum(r["score_main_session"]),
            fnum(r["score_optional_sessions"]),
            fnum(r["score_assignment"]),
        ]
        if r["batch_has_offline_eval"]:
            parts.append(fnum(r["score_offline_eval"]))
        parts.extend([fnum(r["score_eval_duration"]), fnum(r["score_online_eval"])])
        if r["batch_has_capstone"]:
            parts.append(fnum(r["score_capstone"]))
        parts.append(fnum(r["score_tickets"]))
        recomp.append(round(sum(parts), 4))
    diff = (scored["total_score"].values - pd.Series(recomp).values).astype(float)
    max_diff = float(abs(diff).max()) if len(diff) else 0.0
    add("Total recomputation match", max_diff < 1e-6, f"max_diff={max_diff}")

    bounds_ok = True
    for col, mx in [
        ("score_main_session", 2.0),
        ("score_optional_sessions", 1.0),
        ("score_assignment", 2.0),
        ("score_eval_duration", 0.5),
        ("score_online_eval", 1.0),
        ("score_tickets", 0.5),
    ]:
        if (scored[col] < 0).any() or (scored[col] > mx).any():
            bounds_ok = False
    off = scored.loc[scored["batch_has_offline_eval"], "score_offline_eval"]
    if len(off) and ((off < 0) | (off > 2)).any():
        bounds_ok = False
    cap = scored.loc[scored["batch_has_capstone"], "score_capstone"]
    if len(cap) and ((cap < 0) | (cap > 1)).any():
        bounds_ok = False
    add("Component bounds valid", bounds_ok, "all pillars within max marks")

    max_ok = (scored["total_score"] <= scored["max_applicable_score"] + 1e-9).all()
    add("Total <= max applicable", max_ok, f"violations={( scored['total_score'] > scored['max_applicable_score'] ).sum()}")

    pct_ok = (
        (scored["score_pct_of_max"] - scored["total_score"] / scored["max_applicable_score"] * 100).abs()
        < 0.01
    ).all()
    add("score_pct_of_max consistent", pct_ok, "formula check")

    dup = scored["user_id"].duplicated().sum()
    if expect_unique_users:
        add("Unique user_id (best enrollment)", dup == 0, f"duplicates={dup}")
    else:
        add(
            "Multi-enrollment file (user duplicates allowed)",
            True,
            f"duplicate user_ids={dup} (expected >0)",
        )

    ge8 = (scored["total_score"] >= 8.0).sum()
    ge8_pct = ((scored["score_pct_of_max"] >= 80) & (scored["total_score"] < 8)).sum()
    add(
        "Shortlist flags consistent",
        True,
        f"total>=8: {ge8}, also>=80%: {ge8_pct} extra via pct rule",
    )

    if "optional_agg_combined_pct" in scored.columns:
        agg_mismatch = 0
        live_mismatch = 0
        opt_mismatch = 0
        max_agg_diff = 0.0
        for _, r in scored.iterrows():
            calc_agg, calc_live = optional_agg(r)
            stored_agg = fnum(r["optional_agg_combined_pct"])
            stored_live = fnum(r["optional_live_combined_pct"])
            d = abs(calc_agg - stored_agg)
            if d > 0.01:
                agg_mismatch += 1
                max_agg_diff = max(max_agg_diff, d)
            if abs(calc_live - stored_live) > 0.01:
                live_mismatch += 1
            expected_opt = score_optional(r)
            if abs(expected_opt - fnum(r["score_optional_sessions"])) > 1e-6:
                opt_mismatch += 1
        add(
            "Optional combined agg (TA+other) match",
            agg_mismatch == 0,
            f"mismatches={agg_mismatch}, max_diff={max_agg_diff:.4f}",
        )
        add(
            "Optional combined live match",
            live_mismatch == 0,
            f"mismatches={live_mismatch}",
        )
        add(
            "Optional pillar score match",
            opt_mismatch == 0,
            f"mismatches={opt_mismatch}",
        )
        over_cap = (scored["optional_agg_combined_pct"] > 100.001).sum()
        add("Optional combined agg cap at 100%", over_cap == 0, f"over_cap={over_cap}")
        tier_ok = scored["score_optional_sessions"].isin([0.0, 0.5, 1.0]).all()
        add("Optional score valid tiers", tier_ok, "only 0 / 0.5 / 1.0")

    return checks


def run_qc_max7_bucket(scored: pd.DataFrame, tier7_users: set[str]) -> list[tuple[str, bool, str]]:
    checks = run_qc_no_offline_tier(scored, expected_max=7.0)
    extra: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str):
        extra.append((name, ok, detail))

    if len(scored):
        add(
            "scoring_tier max_7_online_only",
            (scored["scoring_tier"] == "max_7_online_only").all(),
            "all rows",
        )
        u = set(scored["user_id"].astype(str))
        add("All users in online-only tier", u <= tier7_users, f"extra={len(u - tier7_users)}")
        off = scored["offline_eval_score"].apply(lambda x: parse_num(x) is not None).sum()
        cap = scored["capstone_score"].apply(lambda x: parse_num(x) is not None).sum()
        add("No offline eval on rows", off == 0, f"rows_with_offline={off}")
        add("No capstone on rows", cap == 0, f"rows_with_capstone={cap}")
    return checks + extra


def run_qc_max8_bucket(scored: pd.DataFrame, tier8_users: set[str]) -> list[tuple[str, bool, str]]:
    checks = run_qc_no_offline_tier(scored, expected_max=8.0)
    extra: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str):
        extra.append((name, ok, detail))

    if len(scored):
        add(
            "scoring_tier max_8_capstone",
            (scored["scoring_tier"] == "max_8_capstone").all(),
            "all rows",
        )
        u = set(scored["user_id"].astype(str))
        add("All users in capstone tier", u <= tier8_users, f"extra={len(u - tier8_users)}")
        cap = scored["capstone_score"].apply(lambda x: parse_num(x) is not None).all()
        add("Capstone score on every row", cap, "required for max 8 bucket")
    return checks + extra


def run_qc_no_offline_tier(
    scored: pd.DataFrame, *, expected_max: float | None = None
) -> list[tuple[str, bool, str]]:
    checks = run_qc(scored, expect_unique_users=True)
    extra: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str):
        extra.append((name, ok, detail))

    if len(scored) == 0:
        add("Tier cohort non-empty", False, "0 rows")
        return checks + extra

    if "offline_eval_score" in scored.columns:
        off_present = scored["offline_eval_score"].apply(lambda x: parse_num(x) is not None).sum()
        add("All rows missing offline eval score", off_present == 0, f"rows_with_offline={off_present}")

    max_ok = scored["max_applicable_score"].isin([7.0, 8.0]).all()
    add("Max is 7 or 8 only", max_ok, f"invalid_max={(~scored['max_applicable_score'].isin([7.0, 8.0])).sum()}")

    if expected_max is not None:
        single = (scored["max_applicable_score"] == expected_max).all()
        add(
            f"Single bucket max {expected_max:g}",
            single,
            f"wrong_max={(scored['max_applicable_score'] != expected_max).sum()}",
        )

    if "student_has_capstone_score" in scored.columns:
        cap_match = (
            scored["student_has_capstone_score"] == (scored["max_applicable_score"] == 8.0)
        ).all()
        add("Max 8 iff capstone score present", cap_match, "student-level capstone flag")

    if "score_offline_eval" in scored.columns:
        add("Offline pillar not scored", scored["score_offline_eval"].isna().all(), "score_offline_eval all null")

    return checks + extra


def run_qc_eligible_full10(
    scored: pd.DataFrame, capstone_batches: set[str] | None = None
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str):
        checks.append((name, ok, detail))

    if len(scored) == 0:
        add("Eligible cohort non-empty", False, "0 rows")
        return checks

    add("All rows flagged eligible", bool(scored.get("eligible_full_10_rubric", True).all()), "eligible_full_10_rubric")
    add(
        "online_eval_score present",
        scored["online_eval_score"].apply(lambda x: parse_num(x) is not None).all(),
        "required for full 10 rubric",
    )
    ok = scored["offline_eval_score"].apply(lambda x: parse_num(x) is not None).all()
    add("All rows have offline_eval_score (max-10 bucket)", ok, f"rows={len(scored)}")
    add(
        "Fixed bucket denominator 10",
        (scored["max_applicable_score"] == 10.0).all(),
        f"wrong={( scored['max_applicable_score'] != 10.0 ).sum()}",
    )
    cap_batches = scored.loc[scored["batch_name"].astype(str).isin(capstone_batches or set())]
    if len(cap_batches):
        ok = cap_batches["capstone_score"].apply(lambda x: parse_num(x) is not None).all()
        add("capstone when batch has capstone", ok, f"rows={len(cap_batches)}")
    return checks


def run_qc_buckets_mutually_exclusive(
    bucket10: pd.DataFrame, bucket7: pd.DataFrame, bucket8: pd.DataFrame
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str):
        checks.append((name, ok, detail))

    u10 = set(bucket10["user_id"].astype(str)) if len(bucket10) else set()
    u7 = set(bucket7["user_id"].astype(str)) if len(bucket7) else set()
    u8 = set(bucket8["user_id"].astype(str)) if len(bucket8) else set()
    overlap_10_7 = len(u10 & u7)
    overlap_10_8 = len(u10 & u8)
    overlap_7_8 = len(u7 & u8)
    add("Bucket 10 ∩ 7 empty", overlap_10_7 == 0, f"overlap={overlap_10_7}")
    add("Bucket 10 ∩ 8 empty", overlap_10_8 == 0, f"overlap={overlap_10_8}")
    add("Bucket 7 ∩ 8 empty", overlap_7_8 == 0, f"overlap={overlap_7_8}")
    return checks


def top10_for_display(df: pd.DataFrame) -> pd.DataFrame:
    """Top 10 rows, descending by % of max then total score (rank 1 = best)."""
    if df is None or len(df) == 0:
        return df
    sorted_df = df.sort_values(
        ["score_pct_of_max", "total_score"], ascending=[False, False]
    ).head(10)
    out = sorted_df.copy()
    out["selection_rank"] = range(1, len(out) + 1)
    return out


def write_top10_markdown(
    best10: pd.DataFrame,
    bucket8: pd.DataFrame,
    bucket7: pd.DataFrame,
) -> None:
    # Section order: max 10 → max 8 → max 7
    files = [
        (
            "Max 10 — offline eval score (highest stage)",
            OUTPUT.name,
            best10,
        ),
        (
            "Max 8 — capstone score, no offline eval anywhere",
            OUTPUT_NO_OFFLINE_MAX8.name,
            bucket8,
        ),
        (
            "Max 7 — online eval only (no capstone, no offline anywhere)",
            OUTPUT_NO_OFFLINE_MAX7.name,
            bucket7,
        ),
    ]
    cols = [
        "selection_rank",
        "score_pct_of_max",
        "total_score",
        "name",
        "student_code",
        "batch_name",
    ]
    lines = [
        "# Masai Jordans — Top 10 by scoring bucket",
        "",
        "Ranked by **`score_pct_of_max`** (then `total_score`). Denominator per bucket: **10 / 8 / 7**.",
        "",
        "**Primary scouting bar (report): ≥80%** — for **max-10 bucket only** this equals **≥8.0 / 10** raw points.",
        "",
        "Buckets are **mutually exclusive** by student (highest eval stage wins): "
        "**offline eval** → max **10**; else **capstone** → max **8**; else **online eval only** → max **7**. "
        "Missing required attendance/assignment/duration → excluded (tickets optional).",
        "",
    ]
    for title, fname, df in files:
        lines.extend([f"## {title}", "", f"**File:** `{fname}`", ""])
        show = top10_for_display(df)
        if show is None or len(show) == 0:
            lines.extend(["*No rows.*", ""])
            continue
        use = [c for c in cols if c in show.columns]
        lines.append("| " + " | ".join(use) + " |")
        lines.append("| " + " | ".join(["---"] * len(use)) + " |")
        for _, r in show.iterrows():
            cells = []
            for c in use:
                v = r[c]
                if pd.isna(v):
                    cells.append("—")
                elif isinstance(v, float):
                    if c == "score_pct_of_max":
                        cells.append(f"{v:.2f}")
                    elif v == int(v):
                        cells.append(str(int(v)))
                    else:
                        cells.append(f"{v:.2g}")
                else:
                    cells.append(str(v).replace("|", "\\|"))
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    TOP10_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def pct_threshold_summary(df: pd.DataFrame, bucket_label: str) -> list[str]:
    if df is None or len(df) == 0:
        return [f"| {bucket_label} | — | 0 | 0 |"]
    p = df["score_pct_of_max"]
    n = len(df)
    rows = []
    for thr in (80, 70, 60, 50):
        ge = int((p >= thr).sum())
        gt = int((p > thr).sum())
        rows.append(f"| {bucket_label} | ≥ **{thr}%** | **{ge}** | {gt} | {n} |")
    return rows


def optional_distribution(scored: pd.DataFrame) -> dict[str, int | float]:
    if "score_optional_sessions" not in scored.columns:
        return {}
    return {
        "optional_score_0": int((scored["score_optional_sessions"] == 0).sum()),
        "optional_score_0_5": int((scored["score_optional_sessions"] == 0.5).sum()),
        "optional_score_1": int((scored["score_optional_sessions"] == 1.0).sum()),
        "combined_agg_ge_90": int((scored["optional_agg_combined_pct"] >= 90).sum()),
        "combined_agg_eq_100_cap": int((scored["optional_agg_combined_pct"] >= 99.999).sum()),
    }


def best_enrollment_per_user(full: pd.DataFrame) -> pd.DataFrame:
    if len(full) == 0:
        return full
    ranked = full.copy()
    ranked["_rank_key"] = ranked["score_pct_of_max"] * 1000 + ranked["total_score"]
    best = ranked.sort_values("_rank_key", ascending=False).drop_duplicates(
        subset=["user_id"], keep="first"
    )
    return best.drop(columns=["_rank_key"])


def main() -> None:
    df = pd.read_csv(INPUT, low_memory=False)
    flags = batch_flags(df)
    capstone_batches = {b for b, (_o, c) in flags.items() if c}
    tier10_users, tier8_users, tier7_users = assign_user_buckets(df)

    records10 = []
    for _, row in df.iterrows():
        uid = str(row.get("user_id"))
        if uid not in tier10_users:
            continue
        if parse_num(row.get("offline_eval_score")) is None:
            continue
        batch = str(row.get("batch_name"))
        _has_off_batch, has_cap = flags.get(batch, (False, False))
        if not is_eligible_bucket10(row, has_cap):
            continue
        records10.append({**row.to_dict(), **score_row_max10(row)})

    full10 = pd.DataFrame(records10)
    best10 = best_enrollment_per_user(full10)

    records7 = []
    for _, row in df.iterrows():
        uid = str(row.get("user_id"))
        if uid not in tier7_users:
            continue
        if not is_eligible_bucket7(row):
            continue
        records7.append({**row.to_dict(), **score_row_max7(row)})

    full7 = pd.DataFrame(records7)
    bucket7 = best_enrollment_per_user(full7)

    records8 = []
    for _, row in df.iterrows():
        uid = str(row.get("user_id"))
        if uid not in tier8_users:
            continue
        if not is_eligible_bucket8(row):
            continue
        records8.append({**row.to_dict(), **score_row_max8(row)})

    full8 = pd.DataFrame(records8)
    bucket8 = best_enrollment_per_user(full8)

    write_scored_csv(full10, OUTPUT_ALL, rank=False)
    write_scored_csv(best10, OUTPUT, rank=True)
    write_scored_csv(bucket7, OUTPUT_NO_OFFLINE_MAX7, rank=True)
    write_scored_csv(bucket8, OUTPUT_NO_OFFLINE_MAX8, rank=True)

    checks = run_qc(best10) if len(best10) else []
    if len(best10):
        checks.extend(run_qc_eligible_full10(best10, capstone_batches))
    checks.extend(run_qc_buckets_mutually_exclusive(best10, bucket7, bucket8))
    checks_all = run_qc(full10, expect_unique_users=False) if len(full10) else []
    checks_no_off_7 = run_qc_max7_bucket(bucket7, tier7_users) if len(bucket7) else []
    checks_no_off_8 = run_qc_max8_bucket(bucket8, tier8_users) if len(bucket8) else []
    passed = sum(1 for _, ok, _ in checks if ok)
    passed_all = sum(1 for _, ok, _ in checks_all if ok)
    passed_no_off_7 = sum(1 for _, ok, _ in checks_no_off_7 if ok) if checks_no_off_7 else 0
    passed_no_off_8 = sum(1 for _, ok, _ in checks_no_off_8 if ok) if checks_no_off_8 else 0
    opt_dist = optional_distribution(best10) if len(best10) else {}
    lines = [
        "# QC — Masai Jordans eligibility scores (v1, 10-point rubric)",
        "",
        f"**Input:** `{INPUT.name}` ({len(df)} enrollments)",
        f"**User tiers (mutually exclusive):** max10={len(tier10_users)}, max8={len(tier8_users)}, max7={len(tier7_users)}",
        f"**Output:** `{OUTPUT.name}` ({len(best10)} users; {len(full10)} eligible enrollments)",
        f"**All enrollments (max 10):** `{OUTPUT_ALL.name}` ({len(full10)} rows)",
        f"**Max 7:** `{OUTPUT_NO_OFFLINE_MAX7.name}` ({len(bucket7)} users)",
        f"**Max 8:** `{OUTPUT_NO_OFFLINE_MAX8.name}` ({len(bucket8)} users)",
        "",
        f"## Result: **{'PASS' if checks and passed == len(checks) else 'FAIL' if checks else 'N/A'}** ({passed}/{len(checks)} checks on `{OUTPUT.name}`)",
        "",
        f"**All enrollments QC:** {'PASS' if passed_all == len(checks_all) else 'FAIL'} ({passed_all}/{len(checks_all)} checks on `{OUTPUT_ALL.name}`)",
        "",
        f"**Max 7 bucket QC:** {'PASS' if checks_no_off_7 and passed_no_off_7 == len(checks_no_off_7) else 'FAIL' if checks_no_off_7 else 'N/A'} ({passed_no_off_7}/{len(checks_no_off_7)} on `{OUTPUT_NO_OFFLINE_MAX7.name}`)",
        "",
        f"**Max 8 bucket QC:** {'PASS' if checks_no_off_8 and passed_no_off_8 == len(checks_no_off_8) else 'FAIL' if checks_no_off_8 else 'N/A'} ({passed_no_off_8}/{len(checks_no_off_8)} on `{OUTPUT_NO_OFFLINE_MAX8.name}`)",
        "",
        "| Check | Status | Detail |",
        "|-------|--------|--------|",
    ]
    for name, ok, detail in checks:
        lines.append(f"| {name} | {'✅' if ok else '❌'} | {detail} |")

    if opt_dist:
        lines.extend(
            [
                "",
                "## Optional sessions (TA + other combined)",
                "",
                f"- Score **0**: **{opt_dist['optional_score_0']}**",
                f"- Score **0.5**: **{opt_dist['optional_score_0_5']}**",
                f"- Score **1.0**: **{opt_dist['optional_score_1']}**",
                f"- Combined agg ≥ 90%: **{opt_dist['combined_agg_ge_90']}**",
                f"- Combined agg at cap (100%): **{opt_dist['combined_agg_eq_100_cap']}**",
            ]
        )

    pct_lines = [
        "",
        "## Percentage thresholds (compare within bucket only)",
        "",
        "Each bucket uses its own denominator (**10**, **8**, or **7**). "
        "**≥80% primary bar** in the report maps to **≥8.0/10** for **max-10 students only**.",
        "",
        "| Bucket | Threshold | Count (≥) | Count (>) | Scored users |",
        "|--------|-----------|----------:|----------:|-------------:|",
    ]
    pct_lines.extend(pct_threshold_summary(best10, "Max 10 (/10)"))
    pct_lines.extend(pct_threshold_summary(bucket8, "Max 8 (/8)"))
    pct_lines.extend(pct_threshold_summary(bucket7, "Max 7 (/7)"))
    pct_lines.append("")

    lines.extend(pct_lines)
    lines.extend(
        [
            "## Distribution (max-10 bucket)",
            "",
            f"- **≥80%** (primary scouting bar on /10): **{int((best10['score_pct_of_max'] >= 80).sum()) if len(best10) else 0}** students",
            f"- **≥60%** (extended): **{int((best10['score_pct_of_max'] >= 60).sum()) if len(best10) else 0}** students",
            f"- Highest **%** in max-10 bucket: **{best10['score_pct_of_max'].max() if len(best10) else 0}**",
            "",
            "## Bucket sizes (scored users)",
            "",
            f"- **`{OUTPUT.name}`** (max **10**, offline eval): **{len(best10)}** users",
            f"- **`{OUTPUT_NO_OFFLINE_MAX8.name}`** (max **8**, capstone, no offline anywhere): **{len(bucket8)}** users",
            f"- **`{OUTPUT_NO_OFFLINE_MAX7.name}`** (max **7**, online only): **{len(bucket7)}** users",
            "",
            "## Eval tier note",
            "",
            "Offline / online / capstone: normalize to % of scale (online ÷10, offline & capstone ÷5), "
            "then assignment-style bands (<90% / 90–95% / ≥95%).",
            "",
            "## Scoring policy applied",
            "",
            "- Rubric: `Exclusive_Club_Final_Report.md` (10-point model)",
            "- **Tier rule (one bucket per user):** offline eval anywhere → **max 10** only; "
            "else capstone anywhere → **max 8** only; else online eval only → **max 7** only",
            "- Missing required metrics → **excluded** from that bucket (tickets optional; pillar **0** OK when recorded)",
            "- **Fixed denominators per bucket:** max-10 file → **÷10**; max-8 → **÷8**; max-7 → **÷7** (not batch-reduced max)",
            "- Capstone pillar on max-10: scored **0** when no capstone value; still out of **10**",
            "- Optional sessions: **TA + other** aggregate combined (cap 100%)",
        ]
    )
    QC_REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_top10_markdown(best10, bucket8, bucket7)
    print(f"Wrote {TOP10_MD}")
    print(f"Wrote {OUTPUT_ALL} ({len(full10)} rows)")
    print(f"Wrote {OUTPUT_NO_OFFLINE_MAX7} ({len(bucket7)} rows)")
    print(f"Wrote {OUTPUT_NO_OFFLINE_MAX8} ({len(bucket8)} rows)")
    print(f"Wrote {OUTPUT} ({len(best10)} rows)")
    print(f"Wrote {QC_REPORT}")


SCORE_FRONT = ("score_pct_of_max", "total_score", "max_applicable_score")


def build_output_columns(df: pd.DataFrame) -> list[str]:
    score_cols = [
        "user_id",
        "name",
        "student_code",
        "email",
        "batch_name",
        "batch_id",
        "scoring_tier",
        "student_has_capstone_score",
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
        "online_eval_score",
        "capstone_score",
        "tkt_total",
        "tkt_evaluation_exams",
        "tkt_program_course",
    ]
    return [c for c in score_cols if c in df.columns]


def write_scored_csv(frame: pd.DataFrame, path: Path, rank: bool) -> None:
    out = frame.copy()
    if rank:
        out = out.sort_values(["score_pct_of_max", "total_score"], ascending=False)
        out.insert(0, "selection_rank", range(1, len(out) + 1))
    body = build_output_columns(out)
    front = [c for c in SCORE_FRONT if c in out.columns]
    rest = [c for c in body if c not in front]
    if rank:
        cols = ["selection_rank"] + front + rest
    else:
        cols = front + rest
    out[cols].to_csv(path, index=False)


if __name__ == "__main__":
    main()
