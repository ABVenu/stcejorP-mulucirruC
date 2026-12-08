# Masai Jordans — Scoring Rubric V1

**Total marks (full program):** 10.0  
**Total marks (no offline evaluation in program):** 8.0  
**Selection:** Leadership to set cut-off; V0 reference **≥ 8.0** on 10-point scale or **≥ 80%** of applicable maximum.  
**One student = one row:** **best-scoring batch enrollment** per `User ID`.

---

## V1 changes from V0

| Area | V0 | V1 |
|------|----|----|
| Main Session | Obedience, **3.0** | **Turning up**, **2.0** |
| Optional Sessions | **1.5** | **1.0** |
| Assignment | **2.0** | **2.0** *(unchanged)* |
| Evaluations | Duration **1.5** + CGPA **1.5** | Offline **2.0**, Duration **0.5**, Online **1.0**, Capstone **1.0** |
| CGPA | In rubric | **Removed** from club score |
| Offline absent | — | Max total **8.0** (offline pillar omitted) |

---

## Eligibility (before scoring)

| Rule | Policy |
|------|--------|
| Missing **Main Session Attendance** (agg or live) | **Out** — not scored |
| Missing **Optional Sessions Attendance** (live and rec both missing / no optional-sessions program) | **Out** — not scored |
| Missing **assignment submission %** | **Out** |
| Missing **online evaluation** metric | **Out** |
| Missing **capstone** score | **Out** *(only if program includes capstone)* |
| Missing **duration spent in eval %** | **Out** |
| Missing **offline evaluation** | **In** — score on **8.0** scale only; offline **2.0** not in total |
| Missing **ticket** data | **Out** — not scored |
| Test / demo accounts | **Out** |

---

## Score summary (weights)

| Criterion | Assertion | Max marks | Share of 10 |
|-----------|-----------|----------:|------------:|
| Main Session Attendance | Turning up | 2.0 | 20% |
| Optional Sessions Attendance | Interests beyond the course | 1.0 | 10% |
| Assignment submission | Dedication | 2.0 | 20% |
| Offline evaluation score | Real hard work | 2.0 | 20% |
| Evaluation duration spent | Genuineness | 0.5 | 5% |
| Online evaluation score | Consistency | 1.0 | 10% |
| Capstone project score | Application mindset | 1.0 | 10% |
| Support tickets | Proactive | 0.5 | 5% |
| **Total** | | **10.0** | **100%** |

> **Scoring rule:** For each criterion, student earns **at most one tier** (highest band), **except** Main Session where **base tier + live bonus** can stack (cap **2.0**). Optional Sessions: **1.0** max *(agg bands; top band includes live-attendance rule — see below)*.

---

## Master rubric — criteria

*Map **Data field(s)** when offline / online / capstone columns are available in the engagement export.*

### Main Session Attendance (max **2.0**) — Turning up

**Fields:** `Agg Attendance Pct Non Ta`, `Live Attendance Pct Non Ta` *(export label “Non Ta” = Main Session)*

| Component | **0** | **0.5** | **1.0** | **+1.0 bonus** | **Max** |
|-----------|:-----:|:-------:|:-------:|:--------------:|:-------:|
| Agg band | ≤ 90% | >90% & <95% | ≥ 95% | — | 1.0 |
| Live bonus | — | — | — | agg **>90%** AND live ÷ agg ≥ **70%** | +1.0 |

**Max for this criterion = 2.0**

---

### Optional Sessions Attendance (max **1.0**)

**Fields:** `Live Attendance Pct Ta` + `Rec Attendance Pct Ta` *(cap agg at 100%)*

| Agg band | Marks |
|----------|------:|
| optional sessions agg **< 90%** | **0** |
| **≥ 90%** and **< 95%** | **0.5** |
| **≥ 95%** | **1.0** |
| optional sessions agg **> 90%** AND live ÷ agg **≥ 70%** *(if not already at 1.0 from agg)* | **1.0** |

**Max for this criterion = 1.0**

---

### Assignment submission (max **2.0**) — Dedication

**Field:** `Assignment Submission Pct` — bands **<90%** / **90–95%** / **≥95%** → **0** / **1.0** / **2.0**

---

### Offline evaluation score (max **2.0**) — Real hard work

**Applies only when the program has offline evaluations.**

| Program flag | Max total | This pillar |
|--------------|----------:|-------------|
| `has_offline_eval = true` | 10.0 | Score **0–2.0** per rubric |
| `has_offline_eval = false` | 8.0 | **Omitted** — do not award 0/2 placeholder |

**Data field(s):** *TBD — platform export*  
**Tier logic:** *TBD — align with product (e.g. normalized offline score bands at 90/95% or rubric points).*

---

### Evaluation duration spent (max **0.5**) — Genuineness

**Field:** `Duration Spent Pct Eval`  
**0** (<90%) · **0.25** (90–95%) · **0.5** (≥95%)

---

### Online evaluation score (max **1.0**) — Consistency

**Data field(s):** *TBD — platform export*  
**Tier logic:** **0** / **0.5** / **1.0** *(thresholds TBD on metric scale).*

---

### Capstone project score (max **1.0**) — Application mindset

**Data field(s):** *TBD — platform export*  
**Tier logic:** **0** / **0.5** / **1.0** *(capstone rubric TBD).*

---

### Tickets (max **0.5**) — Proactive

Same as V0: **0.25** if `Tkt Total` ≥ **10**; **0.25** if eval + program-course tickets ≥ **30%** of total. Fields required for eligibility.

---

## Total score

```
IF has_offline_eval:
  TOTAL = Main Session + Optional Sessions + Assignment + Offline + Duration + Online + Capstone + Tickets   (max 10.0)
ELSE:
  TOTAL = Main Session + Optional Sessions + Assignment + Duration + Online + Capstone + Tickets   (max 8.0)
```

**Comparable % (optional):** `comparable_pct = TOTAL / max_applicable * 100`

---

## Change log

| Date | Version | Change |
|------|---------|--------|
| 2026-10-26 | V1 | Weights & evaluation split per stakeholder feedback; 8-point cap without offline |
