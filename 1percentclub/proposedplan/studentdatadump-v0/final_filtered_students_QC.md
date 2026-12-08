# QC Report — final filtered students.csv
**Generated from:** `student_engagement_metrics_2026-10-25T13_19_23.55171Z.csv`
**Rule:** Rubric in `exclusive_club_scoring_rubric.md`, `club_total_score >= 6`, best row per `User ID`.
**Output:** `final filtered students.csv` — **180** rows, **66** columns.
## Result: **PASS** (16/16 checks passed)

| Check | Status | Detail |
|-------|--------|--------|
| Output file written | ✅ | /Users/inno/Masai/Projects/iit_courses_content_githubrepo/Other Masai Curriculum Projects - Github repo/stcejorP-mulucirruC/1percentclub/proposedplan/studentdatadump/final filtered students.csv |
| Row count > 0 | ✅ | 180 rows |
| Unique User ID (no duplicates) | ✅ | duplicates=0 |
| All scores >= 6.0 | ✅ | min=6.0000, max=8.5000 |
| No test/demo names | ✅ | flagged=0 |
| Score recomputation matches | ✅ | max_diff=0.0 |
| Required field present: Main Session aggregate attendance (`Agg Attendance Pct Non Ta`) | ✅ | missing=0 |
| Required field present: Main Session live attendance (`Live Attendance Pct Non Ta`) | ✅ | missing=0 |
| Required field present: Assignment Submission Pct | ✅ | missing=0 |
| Required field present: Duration Spent Pct Eval | ✅ | missing=0 |
| Required field present: Current Cgpa | ✅ | missing=0 |
| CGPA in 0-10 | ✅ | invalid=0 |
| Optional Sessions Attendance present (live or rec) | ✅ | both_missing=0 |
| All source columns included | ✅ | missing=[] |
| Band counts match prior run | ✅ | {'<6': 0, '6.0-6.99': 154, '7.0-7.99': 23, '8.0-8.99': 3, '9.0-10.0': 0} |
| Best enrollment per user kept | ✅ | users_with_better_other_row=0 |

## Score band distribution

club_score_band
<6            0
6.0-6.99    154
7.0-7.99     23
8.0-8.99      3
9.0-10.0      0

## Column layout

1. Club scoring fields (`club_*`)
2. All original engagement export columns
