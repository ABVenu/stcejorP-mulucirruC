# QC — Masai Jordans eligibility scores (v1, 10-point rubric)

**Input:** `query_result_2026-11-02T09_27_24.446969Z.csv` (55872 enrollments)
**User tiers (mutually exclusive):** max10=6781, max8=3438, max7=14496
**Output:** `filteredstudentsoutof10.csv` (4653 users; 4653 eligible enrollments)
**All enrollments (max 10):** `masai_jordans_eligibility_scores_all_enrollments_v1.csv` (4653 rows)
**Max 7:** `filteredstudents_no_offline_max7.csv` (13540 users)
**Max 8:** `filteredstudents_no_offline_max8.csv` (2915 users)

## Result: **PASS** (20/20 checks on `filteredstudentsoutof10.csv`)

**All enrollments QC:** PASS (12/12 checks on `masai_jordans_eligibility_scores_all_enrollments_v1.csv`)

**Max 7 bucket QC:** PASS (21/21 on `filteredstudents_no_offline_max7.csv`)

**Max 8 bucket QC:** PASS (20/20 on `filteredstudents_no_offline_max8.csv`)

| Check | Status | Detail |
|-------|--------|--------|
| Output rows > 0 | ✅ | 4653 rows |
| Total recomputation match | ✅ | max_diff=0.0 |
| Component bounds valid | ✅ | all pillars within max marks |
| Total <= max applicable | ✅ | violations=0 |
| score_pct_of_max consistent | ✅ | formula check |
| Unique user_id (best enrollment) | ✅ | duplicates=0 |
| Shortlist flags consistent | ✅ | total>=8: 0, also>=80%: 0 extra via pct rule |
| Optional combined agg (TA+other) match | ✅ | mismatches=0, max_diff=0.0000 |
| Optional combined live match | ✅ | mismatches=0 |
| Optional pillar score match | ✅ | mismatches=0 |
| Optional combined agg cap at 100% | ✅ | over_cap=0 |
| Optional score valid tiers | ✅ | only 0 / 0.5 / 1.0 |
| All rows flagged eligible | ✅ | eligible_full_10_rubric |
| online_eval_score present | ✅ | required for full 10 rubric |
| All rows have offline_eval_score (max-10 bucket) | ✅ | rows=4653 |
| Fixed bucket denominator 10 | ✅ | wrong=0 |
| capstone when batch has capstone | ✅ | rows=3967 |
| Bucket 10 ∩ 7 empty | ✅ | overlap=0 |
| Bucket 10 ∩ 8 empty | ✅ | overlap=0 |
| Bucket 7 ∩ 8 empty | ✅ | overlap=0 |

## Optional sessions (TA + other combined)

- Score **0**: **4377**
- Score **0.5**: **17**
- Score **1.0**: **259**
- Combined agg ≥ 90%: **276**
- Combined agg at cap (100%): **191**

## Percentage thresholds (compare within bucket only)

Each bucket uses its own denominator (**10**, **8**, or **7**). **≥80% primary bar** in the report maps to **≥8.0/10** for **max-10 students only**.

| Bucket | Threshold | Count (≥) | Count (>) | Scored users |
|--------|-----------|----------:|----------:|-------------:|
| Max 10 (/10) | ≥ **80%** | **0** | 0 | 4653 |
| Max 10 (/10) | ≥ **70%** | **0** | 0 | 4653 |
| Max 10 (/10) | ≥ **60%** | **3** | 0 | 4653 |
| Max 10 (/10) | ≥ **50%** | **46** | 33 | 4653 |
| Max 8 (/8) | ≥ **80%** | **0** | 0 | 2915 |
| Max 8 (/8) | ≥ **70%** | **1** | 1 | 2915 |
| Max 8 (/8) | ≥ **60%** | **11** | 11 | 2915 |
| Max 8 (/8) | ≥ **50%** | **89** | 66 | 2915 |
| Max 7 (/7) | ≥ **80%** | **13** | 13 | 13540 |
| Max 7 (/7) | ≥ **70%** | **43** | 43 | 13540 |
| Max 7 (/7) | ≥ **60%** | **123** | 123 | 13540 |
| Max 7 (/7) | ≥ **50%** | **307** | 220 | 13540 |

## Distribution (max-10 bucket)

- **≥80%** (primary scouting bar on /10): **0** students
- **≥60%** (extended): **3** students
- Highest **%** in max-10 bucket: **60.0**

## Bucket sizes (scored users)

- **`filteredstudentsoutof10.csv`** (max **10**, offline eval): **4653** users
- **`filteredstudents_no_offline_max8.csv`** (max **8**, capstone, no offline anywhere): **2915** users
- **`filteredstudents_no_offline_max7.csv`** (max **7**, online only): **13540** users

## Eval tier note

Offline / online / capstone: normalize to % of scale (online ÷10, offline & capstone ÷5), then assignment-style bands (<90% / 90–95% / ≥95%).

## Scoring policy applied

- Rubric: `Exclusive_Club_Final_Report.md` (10-point model)
- **Tier rule (one bucket per user):** offline eval anywhere → **max 10** only; else capstone anywhere → **max 8** only; else online eval only → **max 7** only
- Missing required metrics → **excluded** from that bucket (tickets optional; pillar **0** OK when recorded)
- **Fixed denominators per bucket:** max-10 file → **÷10**; max-8 → **÷8**; max-7 → **÷7** (not batch-reduced max)
- Capstone pillar on max-10: scored **0** when no capstone value; still out of **10**
- Optional sessions: **TA + other** aggregate combined (cap 100%)
