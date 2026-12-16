# Glossary: every term you will meet, in plain words

Add a line every time you meet a new word. If you can't explain a term here in one sentence, you don't own it yet.

## Detection basics

| Term | Plain meaning | Example |
|---|---|---|
| **Feature** | A measured property of an event | Packet count, bytes sent, flow duration |
| **Label** | The true answer for an event | "attack" or "normal" |
| **Classifier / detector** | A model that turns features into a score or a decision | LightGBM outputs 0.83 |
| **Score / probability** | How likely the model thinks an event is an attack | 0.83 = "83% sure" (only true if calibrated) |
| **Threshold** | The cut-off that turns a score into an alert | Alert if score ≥ 0.5 |
| **TP (true positive)** | Attack, and we alerted | Caught a port scan |
| **FP (false positive)** | Normal, but we alerted | A false alarm |
| **TN (true negative)** | Normal, and we stayed quiet | Ordinary browsing ignored |
| **FN (false negative)** | Attack, but we stayed quiet | A missed attack |
| **Confusion matrix** | The 2×2 table of TP, FP, TN, FN | |

## Metrics

| Term | Formula | Plain meaning |
|---|---|---|
| **Precision** | TP / (TP + FP) | Of my alerts, how many were real? |
| **Recall** | TP / (TP + FN) | Of the real attacks, how many did I catch? |
| **F1** | 2 · P · R / (P + R) | One number balancing precision and recall |
| **FPR (false-positive rate)** | FP / (FP + TN) | Of normal events, how many did I wrongly flag? |
| **Accuracy** | (TP + TN) / all | Misleading when attacks are rare (the "accuracy trap") |
| **PR-AUC** | Area under the precision–recall curve | Quality across all thresholds, good for rare attacks |

Your thesis reports **precision, recall, F1** per batch, because these are what an analyst feels.

## Shift (why models go stale)

| Term | Plain meaning | Security example |
|---|---|---|
| **Distribution shift** | Test data no longer looks like training data | Any change after deployment |
| **Label shift / prior shift** | Only *how many* attacks changes; attacks look the same | A scan campaign: 10× more scans, same scans |
| **Covariate shift** | The inputs change, but the rule linking inputs to labels stays | New office opens, traffic mix changes |
| **Concept drift** | What an attack *looks like* changes | Attackers switch tools |
| **New class** | A type never seen before | A brand-new botnet |
| **Closed-world assumption** | Assuming test data contains only what training showed | Most IDS papers |
| **Label delay** | Time between an event and its confirmed label | Fraud chargebacks arrive weeks later |
| **Base rate / prior (π)** | How common attacks are | π = 0.02 means 2% |
| **Base-rate fallacy** | Forgetting the base rate; with very rare attacks even a tiny FPR means most alerts are false (Axelsson, 2000) | |

## Your method

| Term | Plain meaning |
|---|---|
| **Calibration** | Making scores honest: of events scored 0.8, about 80% really are attacks |
| **Platt scaling** | Calibrate by fitting an S-shaped (logistic) curve to scores |
| **Isotonic regression** | Calibrate with a flexible staircase that only goes up |
| **Reliability diagram** | Plot of predicted probability vs actual frequency; perfect = diagonal |
| **EM (Expectation–Maximisation)** | Guess the rate → adjust each score with it → average → repeat until stable |
| **BBSE (Black-Box Shift Estimation)** | Use the old confusion matrix to solve for the new rate from today's predicted-alert fraction |
| **Prior correction** | p_new ∝ (π_new / π_train) · p_old, then renormalise |
| **Oracle** | A cheating baseline that knows the true rate; shows the best possible case |

## Evaluation

| Term | Plain meaning |
|---|---|
| **Time-ordered split** | Train on the past, test on the future. Never shuffle time |
| **Data leakage** | Test information sneaking into training; inflates results |
| **Duplicates** | Identical rows across train and test; must be removed |
| **Seed** | Number that fixes randomness so runs repeat exactly |
| **Wilcoxon signed-rank test** | Checks whether method A beats B across many paired runs, without assuming a bell curve |
| **p-value / α = 0.05** | If p < 0.05 the difference is unlikely to be luck |
| **Bootstrap confidence interval** | Resample results many times to see how much a number wobbles |

## Models

| Term | Plain meaning |
|---|---|
| **Logistic Regression** | Weighted sum of features pushed through an S-curve |
| **Random Forest** | Many decision trees vote |
| **Gradient boosting (LightGBM, XGBoost)** | Trees built one after another, each fixing the last one's mistakes |
| **Lightweight** | Fast and cheap to run, fits on modest hardware |
| **Isolation Forest / LOF** | Anomaly detectors; used in RQ3 to spot suspicious labels |
