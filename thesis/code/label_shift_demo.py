"""
Bridging the Label Delay: a tiny, self-contained demo of the thesis idea.

What it shows
-------------
1. Train a lightweight detector when attacks are 2% of traffic.
2. Calibrate its scores so they behave like honest probabilities.
3. Pick the best threshold on validation data (from the training period).
4. Deploy it on three "weeks" with different attack rates:
   quiet (0.2%), normal (2%) and campaign (10%).
5. Compare three ways to set the threshold each week:
   - FIXED: keep the threshold chosen at training time (what most systems do)
   - EM:    estimate the new attack rate from the model's own scores
            (Saerens et al., 2002), no labels needed, then re-pick the threshold
   - ORACLE: pretend we know the true attack rate (best case for this approach)
   Also reports a second label-free estimate, BBSE (Lipton et al., 2018).

The data is synthetic (two Gaussian classes), so the attack *type* never
changes: only the attack *rate* does. That is exactly the "label shift"
assumption. Real data (CIC-IDS2017, IEEE-CIS) comes later in the thesis.

Run:  python label_shift_demo.py      (needs numpy and scikit-learn)
"""

import numpy as np
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import f1_score, precision_score, recall_score

RNG = np.random.default_rng(42)
N_FEATURES = 5
ATTACK_SHIFT = np.array([1.4, 1.1, 0.9, 0.7, 0.5])  # how different attacks look
THRESHOLDS = np.linspace(0.01, 0.99, 99)


def make_traffic(n, attack_rate):
    """Normal events ~ N(0, I); attacks ~ N(ATTACK_SHIFT, I). Label 1 = attack."""
    y = (RNG.random(n) < attack_rate).astype(int)
    X = RNG.normal(size=(n, N_FEATURES)) + np.outer(y, ATTACK_SHIFT)
    return X, y


def em_attack_rate(p, train_rate, iters=200, tol=1e-7):
    """Saerens et al. (2002) EM: estimate today's attack rate from calibrated
    scores p (computed under the training rate), without any labels."""
    p = np.clip(p, 1e-6, 1 - 1e-6)
    rate = train_rate
    for _ in range(iters):
        num = (rate / train_rate) * p                    # adjust each score ...
        den = num + ((1 - rate) / (1 - train_rate)) * (1 - p)
        new_rate = float(np.mean(num / den))             # ... then average
        if abs(new_rate - rate) < tol:
            break
        rate = new_rate
    return rate


def bbse_attack_rate(pred_today, tpr_val, fpr_val):
    """Binary BBSE (Lipton et al., 2018): solve q = TPR*rate + FPR*(1-rate)."""
    q = pred_today.mean()
    return float(np.clip((q - fpr_val) / (tpr_val - fpr_val), 0.0, 1.0))


def best_threshold_for_rate(p_val, y_val, val_rate, new_rate):
    """Pick the F1-best threshold on validation data, re-weighted as if the
    attack rate were new_rate (uses old labels only, never today's)."""
    w_pos = new_rate / val_rate
    w_neg = (1 - new_rate) / (1 - val_rate)
    pos, neg = y_val == 1, y_val == 0
    best_t, best_f1 = 0.5, -1.0
    for t in THRESHOLDS:
        alert = p_val >= t
        tp = w_pos * np.sum(alert & pos)
        fp = w_neg * np.sum(alert & neg)
        fn = w_pos * np.sum(~alert & pos)
        f1 = 2 * tp / (2 * tp + fp + fn) if tp > 0 else 0.0
        if f1 > best_f1:
            best_t, best_f1 = t, f1
    return best_t


def scores(y, p, t):
    pred = (p >= t).astype(int)
    return (precision_score(y, pred, zero_division=0),
            recall_score(y, pred, zero_division=0),
            f1_score(y, pred, zero_division=0))


def main():
    train_rate = 0.02
    X_tr, y_tr = make_traffic(60_000, train_rate)
    X_val, y_val = make_traffic(40_000, train_rate)

    # Lightweight detector + isotonic calibration (Step 0 of the method)
    base = HistGradientBoostingClassifier(max_iter=200, random_state=0)
    model = CalibratedClassifierCV(base, method="isotonic", cv=3)
    model.fit(X_tr, y_tr)

    p_val = model.predict_proba(X_val)[:, 1]
    t_fixed = best_threshold_for_rate(p_val, y_val, train_rate, train_rate)
    pred_val = p_val >= t_fixed
    tpr_val = pred_val[y_val == 1].mean()
    fpr_val = pred_val[y_val == 0].mean()
    print(f"Trained at a {train_rate:.1%} attack rate; fixed threshold = {t_fixed:.2f}\n")

    weeks = [("Quiet week", 0.002), ("Normal week", 0.02), ("Scam campaign", 0.10)]
    header = f"{'Week':<14}{'True rate':>10}{'EM est.':>9}{'BBSE est.':>10}   " \
             f"{'F1 fixed':>9}{'F1 EM':>8}{'F1 oracle':>10}"
    print(header)
    print("-" * len(header))
    for name, rate in weeks:
        X_t, y_t = make_traffic(50_000, rate)
        p_t = model.predict_proba(X_t)[:, 1]

        em_rate = em_attack_rate(p_t, train_rate)
        bbse_rate = bbse_attack_rate(p_t >= t_fixed, tpr_val, fpr_val)

        t_em = best_threshold_for_rate(p_val, y_val, train_rate, em_rate)
        t_or = best_threshold_for_rate(p_val, y_val, train_rate, rate)

        f_fixed = scores(y_t, p_t, t_fixed)[2]
        f_em = scores(y_t, p_t, t_em)[2]
        f_or = scores(y_t, p_t, t_or)[2]
        print(f"{name:<14}{rate:>10.2%}{em_rate:>9.2%}{bbse_rate:>10.2%}   "
              f"{f_fixed:>9.2f}{f_em:>8.2f}{f_or:>10.2f}")

    print("\nRead it like this: when the attack rate moves away from training,")
    print("the FIXED threshold loses F1; EM recovers most of it with no labels.")
    print("Your thesis tests whether this still holds on real, time-ordered data,")
    print("and where it breaks (new attack types = RQ2).")


if __name__ == "__main__":
    main()
