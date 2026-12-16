# Maths track: only the maths your thesis uses

Ten units, in order. Each one says **why your thesis needs it**, where to learn it, what to practise in your maths blocks (Gemini can check your working), a tiny simulation to run, and explain-back questions.

Do roughly **one unit every 1–2 weeks** in your Professor Dave blocks. Units 1–4 and 9 matter most; get those solid before you arrive.

| # | Unit | When | Thesis link |
|---|---|---|---|
| 1 | Probability and Bayes' rule | Prep W1 | Why alerts are mostly false when attacks are rare |
| 2 | Random variables, mean, variance | Prep W3 | Summarising results across days and seeds |
| 3 | Base rates and the precision formula | Prep W2 | The heart of your motivation |
| 4 | Calibration, odds and log-odds | Prep W3–W4 | Platt scaling and the prior-correction formula |
| 5 | Likelihood and maximum likelihood | S1 W1–2 | Why EM works |
| 6 | The EM algorithm | Prep W4, S1 W7 | Your main estimator |
| 7 | Linear algebra: vectors, matrices, solving systems | S1 W3–6 | BBSE inverts a confusion matrix |
| 8 | Calculus: derivatives, gradients, chain rule | S1 W5–8 | How LR and boosting learn |
| 9 | Hypothesis testing: Wilcoxon, bootstrap | Prep W4, S1 W12 | Proving your method really wins |
| 10 | Optimisation basics | Semester 2 | Gradient boosting, model tuning |

**Main free books** (keep PDFs in a local `library/` folder; never commit them):

- Blitzstein & Hwang, *Introduction to Probability*, free online at [probabilitybook.net](http://probabilitybook.net) + lectures at [Stat 110](https://stat110.hsites.harvard.edu/)
- Deisenroth, Faisal & Ong, *Mathematics for Machine Learning* (MML), free PDF at [mml-book.github.io](https://mml-book.github.io)
- James et al., *Introduction to Statistical Learning with Python* (ISLP), free PDF at [statlearning.com](https://statlearning.com)
- Visual intuition: [3Blue1Brown linear algebra](https://3blue1brown.com/topics/linear-algebra), [Seeing Theory](https://seeing-theory.brown.edu)

---

## Unit 1 · Probability and Bayes' rule

**Why:** an alert is evidence. Bayes' rule tells you how much to believe it.

`P(attack | alert) = P(alert | attack) · P(attack) / P(alert)`

- **Learn:** Blitzstein & Hwang ch. 1–2; Stat 110 lectures 1–5; Seeing Theory "Basic probability" and "Compound probability".
- **Practise:** 1% attacks, detector recall 95%, FPR 2%. Find P(attack | alert). Then redo with 0.1% attacks.
- **Simulate:**
  ```python
  import numpy as np
  rng = np.random.default_rng(0)
  attack = rng.random(1_000_000) < 0.01
  alert = np.where(attack, rng.random(attack.size) < 0.95, rng.random(attack.size) < 0.02)
  print("P(attack | alert) =", attack[alert].mean())   # about 0.32
  ```
- **Explain-back:** Why does a better FPR help more than a better recall when attacks are rare?

## Unit 2 · Random variables, mean, variance

**Why:** you'll report "F1 = 0.64 ± 0.03 over 5 seeds". You must know what ± means.

- **Learn:** Blitzstein & Hwang ch. 3–4 (expectation), Khan Academy statistics; MML ch. 6.4.
- **Practise:** by hand, mean and standard deviation of [0.61, 0.66, 0.63, 0.70, 0.60].
- **Simulate:** draw 200 alerts per day with a 2% attack rate for 1,000 days; plot the histogram of attacks per day (it's Binomial).
- **Explain-back:** Why is the attack-rate estimate noisier on a small batch?

## Unit 3 · Base rates and the precision formula

**Why:** this one formula is the reason your thesis exists.

`precision = recall·π / (recall·π + FPR·(1 − π))`

- **Learn:** derive it from Unit 1 in your maths block. Background: Axelsson, "The base-rate fallacy and the difficulty of intrusion detection" (2000).
- **Practise:** table of precision for π ∈ {0.1%, 1%, 10%} with recall 0.9, FPR 0.01. (Answers: about 8%, 48%, 91%.)
- **Simulate:** plot precision vs π on a log x-axis for three FPR values.
- **Explain-back:** Same detector, same threshold. Why does precision change from week to week?

## Unit 4 · Calibration, odds and log-odds

**Why:** EM and threshold resets only work if scores are honest probabilities.

- Odds = p / (1 − p). Log-odds = log(odds). The logistic (sigmoid) function turns log-odds back into p.
- **Prior correction in odds form:** new odds = old odds × [π_new/(1 − π_new)] ÷ [π_train/(1 − π_train)].
- **Learn:** ISLP ch. 4.3 (logistic regression); [scikit-learn calibration guide](https://scikit-learn.org/stable/modules/calibration); Niculescu-Mizil & Caruana 2005.
- **Practise:** p = 0.18 trained at π = 2%. What is p if today's π = 10%? (Answer: about 0.54.)
- **Simulate:** reliability diagram before and after isotonic calibration (prep week 3 notebook).
- **Explain-back:** What does "calibrated" mean in one sentence, with a number?

## Unit 5 · Likelihood and maximum likelihood

**Why:** EM finds the attack rate that makes today's scores most likely.

- **Learn:** MML ch. 8.3 (parameter estimation); StatQuest "Maximum Likelihood".
- **Practise:** you see 7 attacks in 200 events. Write the likelihood for rate π, and show the best π is 7/200.
- **Simulate:** plot the log-likelihood for π from 0.001 to 0.2; mark the peak.
- **Explain-back:** What is the difference between probability and likelihood?

## Unit 6 · The EM algorithm

**Why:** your main estimator.

The loop (Saerens et al. 2002):
1. Start with π = π_train.
2. **E-step:** adjust every score to the current π (prior correction from Unit 4).
3. **M-step:** new π = average of the adjusted scores.
4. Repeat until π stops changing.

- **Learn:** Saerens et al. 2002, section 2; MML ch. 11 (EM for mixtures); `em_attack_rate()` in `thesis/code/label_shift_demo.py`.
- **Practise:** one full iteration by hand with scores [0.9, 0.2, 0.1, 0.05], π_train = 0.02.
- **Simulate:** print π after each iteration and plot how it converges.
- **Explain-back:** Why does EM fail if a brand-new attack type appears?

## Unit 7 · Linear algebra

**Why:** BBSE solves C · w = μ, where C is the confusion matrix. With 2 classes it's one equation; with many attack types it's a matrix inverse.

- **Learn:** 3Blue1Brown *Essence of Linear Algebra* ch. 1–7; MML ch. 2.
- **Practise:** solve a 2×2 system by hand and with `np.linalg.solve`.
- **Simulate:** BBSE for 3 classes (normal, DoS, scan) on synthetic data.
- **Explain-back:** What happens to BBSE if the confusion matrix is nearly impossible to invert?

## Unit 8 · Calculus

**Why:** logistic regression and boosting learn by following gradients.

- **Learn:** 3Blue1Brown *Essence of Calculus*; MML ch. 5.
- **Practise:** derivative of the sigmoid; derivative of log-loss for one example.
- **Simulate:** write gradient descent for logistic regression in 20 lines of NumPy.
- **Explain-back:** What is a gradient, using a hill-walking analogy?

## Unit 9 · Hypothesis testing

**Why:** "EM beat fixed on 9 of 10 days" isn't proof. A test is.

- **Learn:** Demšar 2006 (JMLR), sections on Wilcoxon and Friedman; [scipy wilcoxon](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html); ISLP ch. 13.
- **Practise:** rank 5 paired differences by hand and compute the Wilcoxon W statistic.
- **Simulate:** bootstrap a 95% confidence interval for the mean F1 difference.
- **Explain-back:** What does p = 0.03 mean, and what does it NOT mean?

## Unit 10 · Optimisation basics

**Why:** tuning LightGBM and understanding why boosting works.

- **Learn:** MML ch. 7; ISLP ch. 8 (trees and boosting).
- **Practise:** explain learning rate, number of trees, and early stopping.
- **Explain-back:** Why can a model with a lower training loss do worse on next week's data?
