# Exclusive Club — Scoring Rubric (editable)

**Total marks:** 10  
**Selection:** Total score **≥ 8**  
**One student = one row:** use the **best-scoring batch enrollment** per `User ID` (define tie-break if needed).

---

## Eligibility (before scoring)

| Rule | Policy |
|------|--------|
| Missing **Main Session Attendance** (agg or live) | **Out** — not scored |
| Missing **Optional Sessions Attendance** (live and rec both missing / no optional-sessions program) | **Out** — not scored |
| Missing **assignment submission %** | **Out** |
| Missing **duration spent in eval %** | **Out** |
| Missing **CGPA** | **Out** |
| Missing **ticket** data *(total or fields used for mix)* | **Out** — not scored |
| Test / demo accounts | **Out** |
| CGPA validity | Use only if **0–10**; values **> 10** → treat as **invalid** → **Out** (or fix in source data) |

---

## Score summary (weights)

| Criterion | Max marks | Share of 10 |
|-----------|----------:|------------:|
| Main Session Attendance | 3.0 | 30% |
| Optional Sessions Attendance | 1.5 | 15% |
| Assignment submission | 2.0 | 20% |
| Duration spent in eval | 1.5 | 15% |
| CGPA | 1.5 | 15% |
| Tickets | 0.5 | 5% |
| **Total** | **10.0** | **100%** |

> **Scoring rule:** For each criterion, student earns **at most one tier column** (highest tier they qualify for), **except** Main Session and Optional Sessions where **base tier + live bonus** can stack as documented below.

---

## Master rubric — criteria ↓, buckets →

Edit marks and thresholds in the cells below. Empty cells = not applicable.

### Main Session Attendance (max **3.0**)

**Fields:** `Agg Attendance Pct Non Ta`, `Live Attendance Pct Non Ta` *(platform export label “Non Ta” = **Main Session Attendance**)*

| Criterion | Data field(s) | Required? | **0** | **1.0** | **2.0** | **+1.0 bonus** | **Max** | Notes |
|-----------|---------------|:---------:|:-----:|:-------:|:-------:|:--------------:|:-------:|-------|
| Main Session Attendance — agg band | `Agg Attendance Pct Non Ta` | Yes | Agg ≤ 90% | **> 90% and < 95%** | **≥ 95%** | — | 2.0 | Highest agg band only (not 1+2) |
| Main Session Attendance — live bonus | `Live Attendance Pct Non Ta` + agg | Yes | No bonus | — | — | **+1.0** if agg **> 90%** AND `Live ÷ Agg ≥ 70%` | +1.0 | Stacks on agg band; **max total for this criterion = 3.0** |

**Boundary examples (edit as you prefer):**

| Agg % | Live % | Live ÷ Agg | Agg marks | Bonus | **Main Session total** |
|------:|-------:|-----------:|:---------:|:-----:|:----------------:|
| 88 | 80 | — | 0 | 0 | 0 |
| 92 | 60 | 65% | 1 | 0 | 1 |
| 92 | 70 | 76% | 1 | 1 | 2 |
| 96 | 50 | 52% | 2 | 0 | 2 |
| 96 | 72 | 75% | 2 | 1 | **3** |

---

### Optional Sessions Attendance (max **1.5**)

**Optional Sessions aggregate:** `Live Attendance Pct Ta` + `Rec Attendance Pct Ta` (cap at 100% if you add a rule) *(platform export label “Ta” = **Optional Sessions Attendance**)*

| Criterion | Data field(s) | Required? | **0** | **0.5** | **1.0** | **+0.5 bonus** | **Max** | Notes |
|-----------|---------------|:---------:|:-----:|:-------:|:-------:|:--------------:|:-------:|-------|
| Optional Sessions Attendance — agg band | Live + recorded optional sessions | Yes | optional sessions agg < 90% | **≥ 90% and < 95%** | **≥ 95%** | — | 1.0 | Highest band only |
| Optional Sessions Attendance — live bonus | `Live Attendance Pct Ta` + optional sessions agg | Yes | No bonus | — | — | **+0.5** if optional sessions agg **> 90%** AND `Live ÷ optional sessions agg ≥ 70%` | +0.5 | **Max total for this criterion = 1.5** |

---

### Assignment submission (max **2.0**)

**Field:** `Assignment Submission Pct`

| Criterion | Data field | Required? | **0** | **1.0** | **2.0** | **Max** | Notes |
|-----------|------------|:---------:|:-----:|:-------:|:-------:|:-------:|-------|
| Assignment submission | `Assignment Submission Pct` | Yes | < 90% | **≥ 90% and < 95%** | **≥ 95%** | 2.0 | Highest tier only |

---

### Duration spent in eval (max **1.5**)

**Field:** `Duration Spent Pct Eval`

| Criterion | Data field | Required? | **0** | **1.0** | **1.5** | **Max** | Notes |
|-----------|------------|:---------:|:-----:|:-------:|:-------:|:-------:|-------|
| Duration in eval | `Duration Spent Pct Eval` | Yes | < 90% | **≥ 90% and < 95%** | **≥ 95%** | 1.5 | Highest tier only |

---

### CGPA (max **1.5**)

**Field:** `Current Cgpa` (valid **0–10** only)

| Criterion | Data field | Required? | **0** | **0.5** | **1.0** | **1.5** | **Max** | Notes |
|-----------|------------|:---------:|:-----:|:-------:|:-------:|:-------:|:-------:|-------|
| CGPA | `Current Cgpa` | Yes | < 7 | **≥ 7 and < 8** | **≥ 8 and < 9** | **≥ 9** | 1.5 | Highest tier only |

---

### Tickets (max **0.5** — **5%** of total)

**Fields:** `Tkt Total`, `Tkt Evaluation Exams`, `Tkt Program Course` *(required for eligibility; see above)*

| Criterion | Data field(s) | Required? | **0** | **0.25** | **0.25** | **Max** | Notes |
|-----------|---------------|:---------:|:-----:|:--------:|:--------:|:-------:|-------|
| Ticket volume | `Tkt Total` | Yes | < 10 tickets | **≥ 10 tickets** | — | 0.25 | Edit if you want *fewer* tickets = points |
| Ticket mix | Eval + Course share of total | Yes | Share < 30% | — | **≥ 30%** of `(Tkt Evaluation Exams + Tkt Program Course) ÷ Tkt Total` | 0.25 | Define “Course” = `Tkt Program Course` |

**Ticket mix formula (editable):**

```
ticket_mix_pct = (Tkt Evaluation Exams + Tkt Program Course) / Tkt Total × 100
```

---

## Total score

```
TOTAL = Main Session + Optional Sessions + Assignment + Duration + CGPA + Tickets
```

| Outcome | Rule |
|---------|------|
| **Selected for exclusive club** | `TOTAL ≥ 8` and passed **Eligibility** |
| **Not selected** | `TOTAL < 8` or any required field missing |

---

## Quick reference — all tiers in one row per criterion

| Criterion | 0 | +0.25 | +0.5 | +1.0 | +1.5 | +2.0 | +3.0 (criterion max) |
|-----------|:-:|:-----:|:----:|:----:|:----:|:----:|:--------------------:|
| Main Session Attendance | ≤90% agg | — | — | 90–95% agg (+ live bonus column) | — | ≥95% agg (+ live bonus) | **3** |
| Optional Sessions Attendance | <90% agg | — | 90–95% optional sessions agg (+0.5 live bonus) | — | ≥95% optional sessions agg (+0.5 live bonus) | — | **1.5** |
| Assignment | <90% | — | — | 90–95% | — | ≥95% | **2** |
| Duration eval | <90% | — | — | 90–95% | ≥95% | — | **1.5** |
| CGPA | <7 | ≥7 | ≥8 | ≥9 | — | — | **1.5** |
| Tickets | default | vol / mix each 0.25 | — | — | — | — | **0.5** |

---

## Change log (optional)

| Date | Author | Change |
|------|--------|--------|
| | | |
