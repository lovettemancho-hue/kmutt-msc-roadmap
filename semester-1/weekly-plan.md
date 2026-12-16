# Semester 1 · 16 weeks (Semester 2/2026, about Jan–May 2027)

Your KMUTT courses come first. This plan is the **thesis and self-study track** that runs beside them, about **8–10 hours a week**. When a week is heavy with coursework or exams, do only the line marked ★.

Exact dates depend on SIT's own calendar (ask Aphorn at aphorn@sit.kmutt.ac.th). Weeks are numbered, not dated, so the plan works whenever you start.

**Weekly rhythm:** courses on weekdays → thesis task in 2–3 short sessions → **Saturday build** → **Sunday review** (`templates/weekly-review.md`).

---

### Month 1 · Settle in and get the data

| Wk | Focus | Tasks | Saturday build / deliverable |
|---|---|---|---|
| 1 | **Orientation** | Register, get your student ID and lab access, meet your advisor. ★ Bring the one-page mini thesis (from prep week 4) and ask: "What should my first 8 weeks produce?" Also ask International Affairs whether a course internship is allowed on your student visa | `thesis/notes/advisor-meeting-01.md` with agreed scope |
| 2 | **Literature map** | ★ Add 10 core papers to Zotero (see `reading/reading-list.md`, Tier 2). Read Sommer & Paxson 2010 ("Outside the Closed World") | A table: paper, problem, method, dataset, gap. 10 rows |
| 3 | **Get the data** | ★ Download corrected CIC-IDS2017 CSVs. Load one day in Pandas. Look at columns, label counts, missing values | `notebooks/s1w03_explore.ipynb` |
| 4 | **Prove label shift exists** | ★ Attack rate per capture day and per hour. Remove duplicates first and report how many | **Key figure:** attack rate over time. This is the motivation slide of your proposal |

### Month 2 · Baselines and calibration

| Wk | Focus | Tasks | Saturday build / deliverable |
|---|---|---|---|
| 5 | **Baselines** | ★ Train LR, RF, LightGBM on the earliest days (time split). Pick the threshold on validation. Test on each later day with a **fixed** threshold | Table: precision / recall / F1 per day per model |
| 6 | **Calibration** | ★ Platt vs isotonic. Reliability diagrams, Brier score | `figures/reliability_*.png` |
| 7 | **EM on real data** | ★ Port your EM function. Estimate the attack rate per day and compare with the true rate | Plot: true vs EM rate per day |
| 8 | **BBSE + buffer** | BBSE on real data. ★ If midterms: skip BBSE, just catch up | Plot: EM vs BBSE vs true |

### Month 3 · The core experiment (RQ1)

| Wk | Focus | Tasks | Saturday build / deliverable |
|---|---|---|---|
| 9 | **Threshold reset** | ★ Reset the threshold with each estimate. Compare fixed vs EM vs BBSE vs oracle | **First real RQ1 result table** |
| 10 | **Second dataset** | ★ Same pipeline on IEEE-CIS fraud, split by `TransactionDT` (time) | Same table for fraud |
| 11 | **Controlled shift** | Resample test days to set attack rates (0.1% → 30%). ★ Plot F1 vs attack rate for each method | The "money plot": F1 vs rate, 4 lines |
| 12 | **Statistics** | ★ Wilcoxon signed-rank across days and seeds. Bootstrap confidence intervals | Results with p-values |

### Month 4 · Where it breaks (RQ2) and the proposal

| Wk | Focus | Tasks | Saturday build / deliverable |
|---|---|---|---|
| 13 | **Failure analysis** | ★ Find days where new attack types appear. Does EM–BBSE disagreement grow there? | RQ2 preview plot |
| 14 | **Write** | ★ Proposal draft: introduction, background, method (use your Docs proposal as the base) | `thesis/drafts/proposal-v1` |
| 15 | **Present** | ★ Update the KMUTT deck with your real figures. Rehearse twice | Slides + advisor feedback |
| 16 | **Exams + retrospective** | ★ Exams. Then: what worked, what didn't, plan semester 2 | `progress/log.md` semester summary |

---

## By the end of semester 1 you should be able to

- Explain label shift, calibration, EM and BBSE without notes, with a drawing.
- Show one real figure that proves attack rates change over time.
- Show one table where recalibration beats a fixed threshold, or an honest explanation of why it didn't.
- Have a proposal draft your advisor has read.
