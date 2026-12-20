# Self-study: 13 Jan → 31 Jul 2027 (start at KMUTT in August)

You asked KMUTT to move your start to **August 2027**. Until they reply, and after, use these six months as a head start: by July you'll have done most of semester 1's thesis work, a first real result, and two job-portfolio pieces.

**Same weekly loop as before:** weekday blocks → **Saturday build** → **Sunday review** (`templates/weekly-review.md`) → 10 minutes of Anki daily.
**Same hours:** about 30 a week. Weeks now run **Monday to Sunday**.
**Your existing calendar blocks stay:** M.Sc. self-study 11:00–13:00, cybersecurity 14:00–16:00, maths 16:30–18:30 (SAST).

★ = the one task to keep in a busy week.

---

## 13–17 Jan · Catch-up and rest
Finish anything left from prep weeks 1–4. Rest the weekend. Week 1 starts Monday 18 Jan.

---

## Month 1 · 18 Jan – 14 Feb · Literature and real data

| Week | Thesis / main task | Maths unit | Saturday build |
|---|---|---|---|
| 1 · 18 Jan | ★ Literature map: add the 10 Tier-2 papers (`reading/reading-list.md`) to Zotero; read Sommer & Paxson 2010 | 5 · Likelihood | Literature table: paper, problem, method, dataset, gap |
| 2 · 25 Jan | ★ Download corrected CIC-IDS2017; load one day in Pandas; check columns, labels, missing values | 5 · practice | `notebooks/d02_explore.ipynb` |
| 3 · 1 Feb | ★ Remove duplicates (report how many); attack rate per capture day and per hour | 5 · simulation | **Key figure:** attack rate over time |
| 4 · 8 Feb | Buffer: catch up, tidy the repo, write a one-page "Month 1 report" | Review units 1–5 with Anki | `thesis/drafts/month-1-report.md` |

**Month 1 explain-back:** What is the difference between likelihood and probability? Why must duplicates go before splitting? What does your attack-rate figure prove?

---

## Month 2 · 15 Feb – 14 Mar · Baselines, calibration, EM, BBSE

| Week | Thesis / main task | Maths unit | Saturday build |
|---|---|---|---|
| 5 · 15 Feb | ★ Train LR, RF and LightGBM on the earliest days (time split); fixed threshold on each later day | 6 · EM | Table: precision / recall / F1 per day per model |
| 6 · 22 Feb | ★ Calibrate: Platt vs isotonic; reliability diagrams, Brier score | 6 · practice | `thesis/figures/reliability_*.png` |
| 7 · 1 Mar | ★ EM on real data: estimated vs true attack rate per day | 7 · Linear algebra | Plot: true vs EM rate |
| 8 · 8 Mar | BBSE on real data. ★ Email Dr. Pornchai a one-page progress update with 2 figures; ask who might supervise you | 7 · practice | Plot: EM vs BBSE vs true |

**Month 2 explain-back:** Why does calibration come before EM? How does BBSE use the confusion matrix? Which model needed calibration most, and why?

---

## Month 3 · 15 Mar – 11 Apr · The core result (RQ1)

| Week | Thesis / main task | Maths unit | Saturday build |
|---|---|---|---|
| 9 · 15 Mar | ★ Reset the threshold with each estimate: fixed vs EM vs BBSE vs oracle | 8 · Calculus | **First real RQ1 table** |
| 10 · 22 Mar | ★ Same pipeline on IEEE-CIS fraud, split by `TransactionDT` | 8 · practice | Same table for fraud |
| 11 · 29 Mar | ★ Controlled shift: resample test data to attack rates from 0.1% to 30% | 9 · Hypothesis tests | Plot: F1 vs attack rate, 4 methods |
| 12 · 5 Apr | ★ Wilcoxon signed-rank across days and seeds; bootstrap confidence intervals | 9 · practice | Results with p-values |

**Month 3 explain-back:** Did recalibration beat the fixed threshold, by how much, and is it significant? Where did the oracle beat EM, and why? What does p = 0.03 mean?

---

## Month 4 · 12 Apr – 9 May · Where it breaks (RQ2) and SQL

| Week | Thesis / main task | Maths unit | Saturday build |
|---|---|---|---|
| 13 · 12 Apr | ★ Failure analysis: days with new attack types; does EM–BBSE disagreement grow there? | Anki review | RQ2 preview plot |
| 14 · 19 Apr | ★ Kaggle Learn *Intro to SQL* | 10 · Optimisation | SQL solutions repo, part 1 |
| 15 · 26 Apr | ★ Kaggle Learn *Advanced SQL* | 10 · practice | SQL solutions repo, part 2 |
| 16 · 3 May | ★ Fraud portfolio: choose the threshold by money saved vs analyst hours | Anki review | Cost-based threshold notebook |

**Month 4 explain-back:** Why does a new attack type break the label-shift assumption? Write a SQL query that counts transactions per card per hour. Why is the F1-best threshold not always the money-best one?

---

## Month 5 · 10 May – 6 Jun · Cloud certificate and detection lab

| Week | Thesis / main task | Maths unit | Saturday build |
|---|---|---|---|
| 17 · 10 May | ★ Entry cloud certificate study (AWS Cloud Practitioner or Azure Fundamentals), part 1 | Anki review | Notes and practice-test score |
| 18 · 17 May | ★ Certificate study, part 2 | Anki review | Practice-test score |
| 19 · 24 May | ★ Certificate: final practice tests. Check the exam fee before booking; the learning counts even if you sit it later | Anki review | Exam booked or scheduled |
| 20 · 31 May | ★ Home detection lab: Elastic Security in your Linux VM | Anki review | Lab running, screenshot in repo |

**Month 5 explain-back:** Name 3 cloud security responsibilities that stay with the customer. What does a SIEM do? Which logs would show an SSH brute-force attack?

---

## Month 6 · 7 Jun – 4 Jul · Detection portfolio and proposal

| Week | Thesis / main task | Maths unit | Saturday build |
|---|---|---|---|
| 21 · 7 Jun | ★ Run 3 attacks in your VM; write a Sigma rule for each; map them to MITRE ATT&CK | Anki review | Sigma rule pack + test notes |
| 22 · 14 Jun | ★ Haunted Honeypot: turn its SSH logs into detection rules and a dashboard | Anki review | Honeypot detections |
| 23 · 21 Jun | ★ Write-up 1: "Tuning alert thresholds on CIC-IDS2017" on your GitHub Pages site | Anki review | Published post |
| 24 · 28 Jun | ★ Proposal draft v1: introduction, background, method, your real results | Anki review | `thesis/drafts/proposal-v1.md` |

**Month 6 explain-back:** Explain your thesis in 60 seconds with your real numbers. What is a Sigma rule? What would you change in your method after these results?

---

## July · 5 – 31 Jul · Prepare to travel

| Week | Do |
|---|---|
| 25 · 5 Jul | ★ Update CV and LinkedIn around your thesis and portfolio. Full Anki review |
| 26 · 12 Jul | ★ Visa, travel and housing admin. Email your advisor the proposal draft and results |
| 27–28 · 19 Jul – 1 Aug | Light weeks: rest, pack, travel |

---

## Running beside the plan

- **Cybersecurity blocks:** keep your own study. From April, point it at detection skills: logs, MITRE ATT&CK, Sigma, Linux and network forensics.
- **Funding:** ask KMUTT Financial Aid which scholarships and assistantships are open for the August 2027 intake, and their deadlines.
- **KMUTT reply:** when they confirm August, every semester date in the repo moves one semester later (graduation about May 2029).

## When you arrive in August

Semester-1 weeks 2–13 are already done. Tell your advisor at the first meeting, then start from week 14 (proposal) and RQ2, beside your courses.
