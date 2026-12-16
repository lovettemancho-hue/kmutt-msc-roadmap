# Prep weeks 1–4 (16 Dec 2026 → 12 Jan 2027)

These match the four "M.Sc. prep" blocks already in your Google Calendar (weekdays 11:00–13:00 SAST). Your existing **Maths with Professor Dave** blocks get the maths focus listed for each week.

Every week has the same shape:

- **Goal**: what you will understand by Sunday
- **Wed–Tue**: one task per 2-hour prep block (prep weeks run Wednesday to Tuesday, to match your calendar)
- **Maths focus**: what to study in that week's Maths with Professor Dave blocks
- **Saturday build**: one thing you make and push to GitHub, using what you did Wednesday to Friday; Monday and Tuesday add to it
- **Sunday review**: fill in `templates/weekly-review.md`, answer the explain-back questions out loud without notes

---

## Week 1 · 16–22 Dec · Python and Pandas

**Goal:** load a table of events, count attacks, and calculate an attack rate per day.

| Day | Task (2 h) | Link |
|---|---|---|
| Wed 16 | Set up: install Python, VS Code, Git. Clone this repo and run `python thesis/code/label_shift_demo.py` | [The Missing Semester (Git lecture)](https://missing.csail.mit.edu) |
| Thu 17 | Kaggle Learn **Python**, lessons 1–4 | [kaggle.com/learn](https://www.kaggle.com/learn) |
| Fri 18 | Kaggle Learn **Python**, lessons 5–7 | same |
| Mon 21 | Kaggle Learn **Pandas**, lessons 1–3 (create, read, index, select) | same |
| Tue 22 | Kaggle Learn **Pandas**, lessons 4–6 (summary functions, grouping, sorting). Then redo Saturday's count in one line with `groupby` | same |

**Maths focus: Bayes' rule.** Read Blitzstein & Hwang chapter 2 (conditional probability) at [probabilitybook.net](http://probabilitybook.net). Solve in your maths block (ask Gemini to check your working): "1% of traffic is attacks. The detector catches 95% of attacks and false-alarms on 2% of normal traffic. An alert fires. What's the chance it's a real attack?" (Answer: about 32%.)

**Saturday build (Sat 19):** `notebooks/w01_attack_rates.ipynb`
- Use `make_traffic()` from `thesis/code/label_shift_demo.py` to create 7 "days" with different attack rates.
- With plain Python (a loop and `sum`), print each day's number of events, number of attacks and attack rate.
- On Tue 22, after the Pandas lessons, add a cell that does the same with `df.groupby("day")["label"].mean()` and check the numbers match.

**Explain-back (Sunday, out loud):**
1. What is a feature and what is a label? Give a network example of each.
2. Walk through your Saturday build step by step: how did it get each day's attack rate?
3. Why does a 95%-accurate detector still produce mostly false alarms when attacks are rare?

---

## Week 2 · 23–29 Dec · Machine-learning intuition

**Goal:** train a classifier, move its threshold, and watch precision and recall trade off.

| Day | Task (2 h) | Link |
|---|---|---|
| Wed 23 | Kaggle Learn **Intro to Machine Learning**, lessons 1–4 | [kaggle.com/learn](https://www.kaggle.com/learn) |
| Thu 24 | Kaggle Learn **Intro to ML**, lessons 5–7 (underfitting, overfitting, random forests) | same |
| Fri 25 | Rest day (Christmas) or StatQuest videos: Logistic Regression, Confusion Matrix | [statquest.org](https://statquest.org) |
| Mon 28 | Google ML Crash Course, **Classification** module: thresholds, confusion matrix, precision, recall, ROC | [developers.google.com/machine-learning/crash-course](https://developers.google.com/machine-learning/crash-course) |
| Tue 29 | ISLP chapter 4.1–4.3 (classification, logistic regression), skim only | [statlearning.com](https://statlearning.com) |

**Maths focus: priors, base rates and precision.** Derive in your maths block:
`precision = recall·π / (recall·π + FPR·(1 − π))`. Then fill a table: π = 0.1%, 1%, 10% with recall 0.9, FPR 0.01. Watch precision jump.

**Saturday build:** `notebooks/w02_threshold_sweep.ipynb`
- Train `LogisticRegression` on the synthetic data at a 2% attack rate.
- Sweep the threshold from 0.05 to 0.95 and plot precision, recall and F1.
- Mark the F1-best threshold with a vertical line.

**Explain-back:**
1. Moving the threshold up does what to precision? To recall? Why?
2. Explain the "accuracy trap" with numbers.
3. In the precision formula, which term explodes when π gets tiny?

---

## Week 3 · 30 Dec – 5 Jan · Research skills

**Goal:** read three papers the right way and write one page of notes for each.

| Day | Task (2 h) | Link |
|---|---|---|
| Wed 30 | Read Keshav, **How to Read a Paper** (the three-pass method). Install Zotero and add all 3 papers | [Keshav PDF](https://www.read.seas.harvard.edu/cs161/2019/pdf/keshav16how.pdf) · [zotero.org](https://www.zotero.org) |
| Thu 31 | Paper 1, pass 1 + 2: **Saerens et al. 2002** (the EM method) | [PDF](https://dipot.ulb.ac.be/dspace/bitstream/2013/68391/1/Decaestecker_NeuralComp02.pdf) |
| Fri 1 | Rest (New Year) | |
| Mon 4 | Paper 2, pass 1 + 2: **Lipton et al. 2018** (BBSE) | [arXiv 1802.03916](https://arxiv.org/abs/1802.03916) |
| Tue 5 | Paper 3, pass 1: **Arp et al. 2022, Dos and Don'ts of ML in Computer Security** (sections on the 10 pitfalls) | [arXiv 2010.09470](https://arxiv.org/abs/2010.09470) |

**Maths focus: mean, variance, standard deviation, calibration.** In your maths block: compute mean and SD of a list of F1 scores by hand. Then: "If a model says 0.8 for 100 events and 60 are attacks, is it calibrated?" (No: over-confident.)

**Saturday build:** `notebooks/w03_reliability.ipynb`
- Train a Random Forest, plot a reliability diagram with `CalibrationDisplay` from scikit-learn.
- Calibrate it with `CalibratedClassifierCV(method="isotonic")` and plot again.
- Guide: [scikit-learn probability calibration](https://scikit-learn.org/stable/modules/calibration)
- Also commit your Saerens note into `thesis/notes/`. Add the Lipton and Arp notes on Mon 4 and Tue 5.

**Explain-back:**
1. In one sentence: what problem does Saerens 2002 solve?
2. What are Keshav's three passes, and what do you get from each?
3. What does a point *below* the diagonal on a reliability diagram mean?

(Lipton and Arp come after this Sunday, so their questions are in week 4's review.)

---

## Week 4 · 6–12 Jan · Mini thesis notebook

**Goal:** run your whole thesis idea end-to-end on toy data and explain every line.

| Day | Task (2 h) |
|---|---|
| Wed 6 | Run `thesis/code/label_shift_demo.py`. Read it top to bottom. Comment every function in your own words |
| Thu 7 | Change the three weekly attack rates (try 0.1%, 5%, 30%). Record F1 fixed vs EM vs oracle |
| Fri 8 | Write the EM loop yourself from scratch without looking, then compare with the demo |
| Mon 11 | Plot: true rate vs EM estimate vs BBSE estimate for 10 different rates |
| Tue 12 | Write `thesis/drafts/mini-thesis-v0.md`: one page, problem → method → toy result → what could break |

**Maths focus: the Wilcoxon signed-rank test and EM.** In your maths block: rank the differences between two lists of F1 scores by hand (5 pairs). Read the [scipy wilcoxon docs](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html). Then walk through one EM iteration on paper with 4 scores.

**Saturday build (Sat 9):** `notebooks/w04_mini_thesis.ipynb` with Thursday's results table and Friday's EM loop written from scratch. On Mon 11, add the true-vs-estimated rate plot to the same notebook.

**Explain-back:**
1. Why does EM need *calibrated* scores?
2. In the quiet week, why is the EM estimate weakest?
3. Explain your thesis to a non-technical friend in 60 seconds. Record it on your phone.
4. From week 3: what does Lipton 2018 (BBSE) add beside EM, and name 3 of the 10 pitfalls from Arp et al. that could hurt your thesis.

---

## After week 4

- **If classes start in January 2027:** go to `semester-1/weekly-plan.md`.
- **If you defer to August 2027:** follow the "Deferral track" in `ROADMAP.md` and start semester 1 weeks 2–9 early as self-study. You'll arrive with real results.
