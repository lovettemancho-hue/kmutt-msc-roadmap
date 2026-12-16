# Reading list

Ordered by when you need it. Read with Keshav's three-pass method and write notes with `paper-notes-template.md`. Save every paper in Zotero.

**Rule for PDFs:** download them into a local `library/` folder (already ignored by Git). Publishing someone else's book or paper PDFs in a public repo isn't allowed for most of these, so the repo keeps links only.

---

## Tier 0 · How to study and do research (prep weeks)

| What | Link | Why |
|---|---|---|
| Keshav, *How to Read a Paper* | [PDF](https://www.read.seas.harvard.edu/cs161/2019/pdf/keshav16how.pdf) | The three-pass method you'll use for everything |
| MIT *The Missing Semester* (shell, Git) | [missing.csail.mit.edu](https://missing.csail.mit.edu) | Tools every grad student needs |
| Zotero | [zotero.org](https://www.zotero.org) | Reference manager, free |
| Overleaf | [overleaf.com/learn](https://www.overleaf.com/learn) | LaTeX for your thesis and papers |

## Tier 1 · Foundations (prep weeks → semester 1)

| What | Link | Read |
|---|---|---|
| Kaggle Learn: Python, Pandas, Intro ML, Intermediate ML | [kaggle.com/learn](https://www.kaggle.com/learn) | Prep W1–W2 |
| Google ML Crash Course (Classification module) | [developers.google.com/machine-learning/crash-course](https://developers.google.com/machine-learning/crash-course) | Prep W2 |
| ISLP: *Introduction to Statistical Learning with Python* | [statlearning.com](https://statlearning.com) | Ch. 2, 4, 5, 8 in semester 1; ch. 13 in semester 2 |
| Blitzstein & Hwang, *Introduction to Probability* | [probabilitybook.net](http://probabilitybook.net) | Ch. 1–4 |
| *Mathematics for Machine Learning* | [mml-book.github.io](https://mml-book.github.io) | Ch. 2, 5, 6, 8, 11 (see maths track) |
| *Dive into Deep Learning*, §3.6 Environment and Distribution Shift | [d2l.ai](https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html) | Clearest short intro to covariate, label and concept shift. Read in prep W3 |
| StatQuest videos | [statquest.org](https://statquest.org) | Any topic that confuses you |

## Tier 2 · Your thesis core (semester 1, the 10 papers for your literature map)

| # | Paper | Link | What to take from it |
|---|---|---|---|
| 1 | Saerens, Latinne & Decaestecker (2002), *Adjusting the Outputs of a Classifier to New a Priori Probabilities* | [PDF](https://dipot.ulb.ac.be/dspace/bitstream/2013/68391/1/Decaestecker_NeuralComp02.pdf) | The EM estimator you use |
| 2 | Lipton, Wang & Smola (2018), *Detecting and Correcting for Label Shift with Black Box Predictors* (BBSE) | [arXiv 1802.03916](https://arxiv.org/abs/1802.03916) | Your second estimator and its conditions |
| 3 | Alexandari, Kundaje & Shrikumar (2020), *Maximum Likelihood with Bias-Corrected Calibration is Hard-To-Beat at Label Shift Adaptation* | [arXiv 1901.06852](https://arxiv.org/abs/1901.06852) | Why calibration + EM is a strong baseline |
| 4 | Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities with Supervised Learning* | [mlanthology](https://mlanthology.org/icml/2005/niculescumizil2005icml-predicting) | Which models need calibration; Platt vs isotonic |
| 5 | Sommer & Paxson (2010), *Outside the Closed World: On Using Machine Learning for Network Intrusion Detection* | [DOI 10.1109/SP.2010.25](https://doi.org/10.1109/SP.2010.25) | The classic "closed world" critique |
| 6 | Arp et al. (2022), *Dos and Don'ts of Machine Learning in Computer Security* | [arXiv 2010.09470](https://arxiv.org/abs/2010.09470) | The 10 pitfalls your evaluation must avoid |
| 7 | Axelsson (2000), *The Base-Rate Fallacy and the Difficulty of Intrusion Detection* | search the title on Google Scholar | Why rare attacks break precision |
| 8 | Li & Liu (2026), *Prior Shift in Disguise: Rethinking the Evaluation of Data Augmentation for Rare-Attack Network Intrusion Detection* | [arXiv 2612.00810](https://arxiv.org/abs/2612.00810) | The paper that pushed your topic change. Know exactly how yours differs |
| 9 | Zhao, Di Monda, Ciuonzo, Wang & Pescapè (2026), *Network Intrusion Detection Adaptability under Spurious Labels: A Noise-Aware Few-Shot Class-Incremental Learning Framework* | [arXiv 2611.21473](https://arxiv.org/abs/2611.21473) | The paper you read on closed-world training and noisy labels. Deep learning; your contrast is lightweight + label-free |
| 10 | Bouke et al. (2026), *Multi-Level Distributional Entropy from Flow Summary Statistics for Explainable Network Intrusion Detection* | [arXiv 2606.29797](https://arxiv.org/abs/2606.29797) | In a live-style replay, scores still ranked attacks well but a fixed threshold caught only 8% of attacks. Strong motivation |

Also useful: Mousavipour, Dimanchev & Ghaderi, *Shift Detection and Adaptation for Network Intrusion Detection* (NetSight, [arXiv 2508.15100](https://arxiv.org/abs/2508.15100)), and for RQ3 the ICML 2025 paper by Das et al. on retraining with predicted hard labels (search its title on arXiv).

## Tier 3 · Data (semester 1, weeks 3 and 10)

| Dataset | Link | Notes |
|---|---|---|
| CIC-IDS2017 (original page) | [unb.ca/cic/datasets/ids-2017](https://www.unb.ca/cic/datasets/ids-2017.html) | Know the 5 capture days and attack schedule |
| Corrected CIC-IDS2017 (Engelen et al., 2021) | [DistriNet tools and datasets](https://intrusion-detection.distrinet-research.be/WTMC2021/tools_datasets.html) | **Use this one**, the original has labelling errors |
| Liu et al. (2022), *Error Prevalence in NIDS Datasets* | search the title on Google Scholar | Explains the errors; cite it with Engelen |
| IEEE-CIS Fraud Detection | [Kaggle competition](https://www.kaggle.com/competitions/ieee-fraud-detection) | Join the competition to download. About 3.5% fraud |

## Tier 4 · Evaluation (semester 1, week 12)

| What | Link |
|---|---|
| Demšar (2006), *Statistical Comparisons of Classifiers over Multiple Data Sets* | [JMLR](https://www.jmlr.org/papers/v7/demsar06a.html) |
| scikit-learn probability calibration guide | [scikit-learn.org](https://scikit-learn.org/stable/modules/calibration) |
| scipy Wilcoxon signed-rank test | [docs.scipy.org](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html) |

---

## Weekly reading target

- **Prep weeks:** 1 paper a week, passes 1–2.
- **Semester 1:** 2 papers a week, pass 1; one of them pass 2.
- **Always:** every paper gets a note in `thesis/notes/` and a row in your literature map.
