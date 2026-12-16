# Jobs to target

Two jobs your thesis already prepares you for: **detection engineer** and **fraud data scientist**. Each needs a few extra skills and 3–4 portfolio pieces you can show employers by mid-2028.

|  | Detection engineer | Fraud data scientist |
|---|---|---|
| **What you'd do** | Write and tune the rules and ML models that raise security alerts; cut false alarms; hunt for threats the rules miss | Build models that flag fraudulent payments, accounts or orders; set thresholds that balance losses against analyst time |
| **Skills your thesis gives you** | Precision, recall, thresholds, label shift, CIC-IDS2017 network flows, lightweight models | Rare-event models, calibration, time-ordered evaluation, IEEE-CIS fraud data, LightGBM and XGBoost |
| **Skills to add** | Logs (network, Windows, cloud), MITRE ATT&CK, detection rules in Sigma, one SIEM (Elastic or Splunk) | SQL, transaction features ("how many purchases in the last hour"), cost-based thresholds, explaining models with SHAP |
| **Job titles to search** | Detection engineer, SOC analyst, threat detection engineer, security analytics engineer | Fraud data scientist, fraud analyst, risk data scientist, anti-fraud ML engineer |

## Portfolio pieces

### Detection engineer
- [ ] **Thesis repo**: label-free threshold recalibration on CIC-IDS2017
- [ ] **Home detection lab**: Elastic Security + [Sigma rules](https://github.com/SigmaHQ/sigma) tested against attacks you run in your Linux VM; map each rule to [MITRE ATT&CK](https://attack.mitre.org)
- [ ] **Haunted Honeypot detections**: turn its SSH logs into detection rules and an alert dashboard
- [ ] **Write-up**: "Tuning alert thresholds on CIC-IDS2017" on your GitHub Pages site

### Fraud data scientist
- [ ] **Thesis repo**: the IEEE-CIS part, with a time-ordered split and recalibration
- [ ] **Cost-based threshold notebook**: choose the fraud threshold by money saved vs analyst hours, not by F1
- [ ] **SQL practice set**: Kaggle Learn *Intro to SQL* and *Advanced SQL* ([kaggle.com/learn](https://www.kaggle.com/learn)), solutions in a repo
- [ ] **Write-up**: "Why fraud models break when fraud rates change", with SHAP plots explaining the model

## When to build each piece

| When | Build |
|---|---|
| Semester 1 | The thesis repo itself; it counts for both jobs |
| Jun–Jul 2027 break | Home detection lab (Elastic + Sigma), beside the cloud certificate |
| Semester 2 | SQL; the cost-based fraud threshold notebook |
| Semester 3 | Haunted Honeypot detections; publish both write-ups on GitHub Pages |
| Jun–Jul 2028 break | CV, LinkedIn, and a GitHub profile with these pieces pinned |
| Semester 4 | Apply |

## Where to look

- **Bangkok:** [JobsDB Thailand](https://th.jobsdb.com), [JobThai](https://www.jobthai.com), LinkedIn
- **Canada:** [Job Bank](https://www.jobbank.gc.ca), under NOC 21220 (cybersecurity specialists) and NOC 21211 (data scientists). Work in Thailand that clearly matches one of these NOC codes is easier to count for Express Entry.

**Backup roles** if these are scarce: SOC analyst as a first step, ML engineer, data scientist, cloud security engineer.
