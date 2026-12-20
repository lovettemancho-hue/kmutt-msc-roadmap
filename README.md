# KMUTT M.Sc. CS roadmap · Bridging the Label Delay

My two-year study plan, maths track, reading list and thesis code for the M.Sc. in Computer Science at KMUTT's School of Information Technology (start: Semester 2/2026).

> **New here? Open [START_HERE.md](START_HERE.md) first.** It tells you which one file to open this week.

**Thesis:** *Bridging the Label Delay: Label-Free Recalibration of Lightweight Intrusion and Fraud Detectors When Attack Rates Shift.*
In one line: when attack rates change and true labels are still weeks away, estimate the new rate from the model's own scores and reset the alert threshold, with no new labels.

---

## What's in here

| File / folder | What it's for |
|---|---|
| [`ROADMAP.md`](ROADMAP.md) | The whole 2 years on one page, plus the deferral option |
| [`WEEKLY_RHYTHM.md`](WEEKLY_RHYTHM.md) | Your week: Learn (Mon–Fri) → Build (Sat) → Review (Sun) |
| [`prep/weeks-01-04.md`](prep/weeks-01-04.md) | **Start here.** Day-by-day plan, 16 Dec 2026 – 12 Jan 2027 |
| [`deferral/jan-jul-2027.md`](deferral/jan-jul-2027.md) | Six months of self-study before starting in August 2027 |
| [`semester-1/weekly-plan.md`](semester-1/weekly-plan.md) | 16 weeks of thesis work beside your courses |
| [`semesters-2-4.md`](semesters-2-4.md) | Month-by-month to graduation |
| [`maths/maths-track.md`](maths/maths-track.md) | 10 maths units, only what the thesis uses, with exercises and simulations |
| [`reading/reading-list.md`](reading/reading-list.md) | Books, papers and datasets with links, in the order you need them |
| [`GLOSSARY.md`](GLOSSARY.md) | Every term in plain words |
| [`careers/jobs-to-target.md`](careers/jobs-to-target.md) | The two jobs to aim for, skills to add, portfolio pieces to build |
| [`thesis/`](thesis/) | Thesis summary, notes, drafts and code |
| [`templates/weekly-review.md`](templates/weekly-review.md) | Sunday review sheet |
| [`progress/log.md`](progress/log.md) | Your weekly log |

---

## Quick start

```bash
git clone https://github.com/lovettemancho-hue/kmutt-msc-roadmap.git
cd kmutt-msc-roadmap
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r thesis/code/requirements.txt
python thesis/code/label_shift_demo.py
```

---

## Progress checklist

### Prep (16 Dec 2026 – 12 Jan 2027)
- [ ] W1 · Python & Pandas · build: `w01_attack_rates.ipynb`
- [ ] W2 · ML intuition · build: `w02_threshold_sweep.ipynb`
- [ ] W3 · Research skills, 3 papers · build: `w03_reliability.ipynb` + 3 notes
- [ ] W4 · Mini thesis · build: `w04_mini_thesis.ipynb` + `mini-thesis-v0.md`

### Self-study (13 Jan – 31 Jul 2027)
- [ ] Month 1 · Literature map + attack-rate figure on real data
- [ ] Month 2 · Baselines, calibration, EM and BBSE on real data; update emailed to Dr. Pornchai
- [ ] Month 3 · First real RQ1 table + significance tests
- [ ] Month 4 · RQ2 preview, SQL, cost-based fraud notebook
- [ ] Month 5 · Cloud certificate + home detection lab
- [ ] Month 6 · Sigma rules, honeypot detections, first write-up, proposal draft v1
- [ ] July · CV, LinkedIn, travel

### Semester 1 (Aug – Dec 2027 if the deferral is confirmed; weeks 2–13 done during self-study)
- [ ] W1 Advisor meeting, scope agreed
- [ ] W2 Literature map (10 papers)
- [ ] W3 Data downloaded and explored
- [ ] W4 Figure: attack rate shifts over time
- [ ] W5 Baselines with fixed threshold
- [ ] W6 Calibration + reliability diagrams
- [ ] W7 EM on real data
- [ ] W8 BBSE on real data
- [ ] W9 First RQ1 table
- [ ] W10 IEEE-CIS fraud pipeline
- [ ] W11 F1 vs attack-rate plot
- [ ] W12 Wilcoxon + bootstrap
- [ ] W13 RQ2 failure analysis
- [ ] W14 Proposal draft
- [ ] W15 Proposal slides
- [ ] W16 Exams + retrospective

### Semesters 2–4
- [ ] Internship question asked (semester 1)
- [ ] Entry cloud certificate (Jun–Jul 2027)
- [ ] Proposal defended
- [ ] Full RQ1 + RQ2 results
- [ ] RQ3 (stretch) results
- [ ] Paper submitted
- [ ] Decided: job or Ph.D. (Jun–Jul 2028)
- [ ] Job applications sent (semester 4)
- [ ] Thesis draft complete
- [ ] Defence passed

### Maths units
- [ ] 1 Bayes · [ ] 2 Mean & variance · [ ] 3 Base rates · [ ] 4 Calibration & log-odds · [ ] 5 Likelihood
- [ ] 6 EM · [ ] 7 Linear algebra · [ ] 8 Calculus · [ ] 9 Hypothesis tests · [ ] 10 Optimisation

---

## Rules for this repo

- **No datasets or PDFs in Git.** They're large and mostly not ours to publish. `.gitignore` already blocks `data/`, `library/`, `*.csv` and `*.pdf`.
- **Commit every Saturday** with a clear message, e.g. `w02: threshold sweep plot`.
- **Notebooks go in `notebooks/`**, figures in `thesis/figures/`, paper notes in `thesis/notes/`.
