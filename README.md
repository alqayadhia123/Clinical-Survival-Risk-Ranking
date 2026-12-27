# Clinical Survival Risk Ranking

Research code for the Novartis Breast Cancer Progression Prediction task. The objective is **within-study relative risk ranking after the Day-99 landmark**, not diagnosis, treatment selection, or individual clinical prediction.

## Research contract

- Endpoint fields: `PROGRESS` (event indicator) and `PROGRESSDAY` (event or censoring time); verify their official coding before fitting.
- Landmark: Day 99. Only information available on or before Day 99 may enter the feature matrix.
- Higher `prediction` means higher risk of earlier progression.
- The competition score is a domain-stratified Harrell concordance index: calculate within each `STUDYTYPE` and average the study-specific scores equally. The test cohort includes a study domain absent from labeled training data, so its performance cannot be estimated from registry-only CV.
- The supplied local test file may be a placeholder. Never hard-code its row count, IDs, or study proportions.

## Competition compliance

Operational checklist: [`reports/COMPETITION_COMPLIANCE.md`](reports/COMPETITION_COMPLIANCE.md). It captures submission limits, team/data-sharing restrictions, external-data/model provenance, and winner obligations. Re-check the live Kaggle rules before each submission.

## Data governance

Competition data is subject to the competition rules and must not be redistributed or exposed to people outside the permitted team. This repository is public: **do not commit raw clinical data, patient-level exports, identifiable information, or restricted artifacts**. Review existing public archives and remove or restrict them if their publication is not permitted. Keep raw data outside Git and point `COMPETITION_DATA_DIR` to a local/Kaggle input directory.

This project is research software, not a medical device. Outputs are not clinical advice and must not be used for diagnosis, prognosis communication, or treatment decisions.

## Layout

- `configs/`: explicit, versioned experiment configuration.
- `src/survival_ranking/`: data loading, validation, landmark features, metrics and submission checks.
- `tests/`: synthetic-data unit tests; no patient records.
- `reports/`: audit and validation plans.
- `notebooks/`: exploratory notebooks; keep reproducible logic in `src/`.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
export COMPETITION_DATA_DIR=/path/to/competition-data
survival-ranking audit
pytest
```

Expected input layout: `train.csv`, `test.csv`, `sample_submission.csv`, and the eight auxiliary tables named `ECG`, `ECOG`, `PriorMED`, `PriorRAD`, `PriorSUR`, `QS1`, `QS2`, `VS` (CSV extension; see `configs/base.yaml`). The loader reports missing files rather than guessing.

## Current status

The scaffold and tests are an engineering baseline. No model has been trained by this package, no score is claimed, and no competition submission is certified. Confirm endpoint semantics, time origin, Day-99 eligibility, metric tie handling, and every auxiliary table's temporal rules against the official competition materials before training.

## Reproducibility

Set a seed, record package versions, retain audit JSON/CSV outputs, and keep patient-level outputs out of public Git. Every model comparison must use identical patient folds and fold-local preprocessing. Feature selection and ensemble weights must be selected inside training folds, not on held-out folds.
