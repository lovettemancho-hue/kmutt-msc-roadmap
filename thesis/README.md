# Thesis: Bridging the Label Delay

**Full title:** Bridging the Label Delay: Label-Free Recalibration of Lightweight Intrusion and Fraud Detectors When Attack Rates Shift

## The problem in one picture

A detector is trained when attacks are, say, 2% of traffic. It picks a threshold ("alert if score ≥ 0.18") that works well at 2%.

Then the world changes:

| Week | Attack rate | What happens with the old threshold |
|---|---|---|
| Quiet week | 0.2% | Almost every alert is a false alarm, analysts drown |
| Normal week | 2% | Works as designed |
| Scam campaign | 10% | Threshold is too strict, real attacks slip through |

The true labels ("was this really an attack?") arrive days or weeks later. That gap is the **label delay**. During it, nobody can retrain the model with fresh labels.

## What my thesis does

During the label delay, **without any new labels**:

1. **Calibrate** the detector's scores so a score of 0.8 really means "about 80% chance of attack" (Platt or isotonic).
2. **Collect a batch** of today's unlabeled events.
3. **Estimate today's attack rate** from the model's own scores:
   - **EM** (Saerens et al., 2002): repeatedly adjust scores and average them until the rate stops changing.
   - **BBSE** (Lipton et al., 2018): use the confusion matrix measured on old validation data and solve for the rate.
4. **Reset the threshold** for the new rate:
   `p_new(attack | x) ∝ (π_new / π_train) · p(attack | x)`
5. **Retrain properly** when the real labels finally arrive.

## Research questions

- **RQ1.** On time-ordered real data (CIC-IDS2017 corrected, IEEE-CIS fraud), does label-free recalibration recover precision, recall and F1 compared with a fixed threshold, and how close does it get to an "oracle" that knows the true rate?
- **RQ2.** When the label-shift assumption breaks (brand-new attack types, concept drift), can disagreement between the EM and BBSE estimates act as a warning signal?
- **RQ3 (stretch).** If a few noisy labels are available, does cleaning them (Isolation Forest, LOF, or consensus-based retraining) improve recalibration?

## Models and data

- **Models:** Logistic Regression, Random Forest, LightGBM, XGBoost. All lightweight, all fast.
- **Data:** corrected CIC-IDS2017 (5 capture days, about 2.8 million flows), IEEE-CIS fraud (about 3.5% fraud), optional CSE-CIC-IDS2018.
- **Protocol:** remove duplicates, split by **time** (never randomly), compare methods with the Wilcoxon signed-rank test (α = 0.05).

## Code

`code/label_shift_demo.py` runs the whole idea on synthetic data in a few seconds:

```bash
cd thesis/code
pip install -r requirements.txt
python label_shift_demo.py
```

Example output (your numbers will be close):

```
Week           True rate  EM est. BBSE est.    F1 fixed   F1 EM F1 oracle
Quiet week         0.20%    0.03%     0.31%        0.11    0.18      0.20
Normal week        2.00%    2.20%     2.27%        0.41    0.41      0.41
Scam campaign     10.00%   10.59%    10.29%        0.58    0.64      0.64
```

How to read it: when the attack rate moves away from training, the fixed threshold loses F1. The EM reset gets most of it back with zero new labels. In the quiet week EM underestimates the rate (0.03% vs 0.20%): very rare attacks are hard to estimate from a small batch. That weakness is worth studying in the thesis.

## Folder plan (fills up over the two years)

```
thesis/
  code/          scripts and notebooks
  notes/         paper notes (use reading/paper-notes-template.md)
  figures/       plots you will reuse in the proposal and thesis
  drafts/        proposal and chapter drafts
```
