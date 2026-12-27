# Validation plan and release gates

## Gate 0 — data governance
- Confirm competition rules and permitted storage/sharing.
- Keep patient-level files outside public Git.
- Record file names, byte sizes and SHA-256 in a private/local manifest only; do not publish patient data or identifying metadata.

## Gate 1 — schema and identity
- Verify all required core and auxiliary files are present.
- Verify unique, non-null patient IDs within each patient-level table where required.
- Check train/test ID overlap and duplicate longitudinal records.
- Confirm submission template columns and dynamic ID alignment.

## Gate 2 — endpoint and landmark
- Confirm event coding, time origin, censoring definition, and eligibility at Day 99 from official materials.
- Confirm all training durations exceed the landmark as expected; investigate exceptions rather than silently filtering.
- Exclude post-landmark measurements and any variables derived from outcomes or follow-up duration.

## Gate 3 — feature engineering
- Aggregate only eligible records on/before Day 99.
- Resolve same-day duplicate measurements with a documented rule.
- Fit imputation, scaling, encoding, feature selection and calibration within each training fold.
- Separate biological/clinical features from observation-process features; test each block as an ablation.

## Gate 4 — validation
- Use patient-level repeated stratified folds for registry-only development.
- Report fold-level and pooled OOF Harrell C, uncertainty intervals, event counts and comparable-pair counts.
- Use identical folds for every candidate.
- State explicitly that registry-only validation cannot estimate trial-domain performance.
- Avoid tuning on public leaderboard feedback.

## Gate 5 — submission
- Generate predictions for the actual runtime test rows; never hard-code placeholder size.
- Rank/transform within study only if consistent with the official scoring structure and test-time protocol.
- Validate exact IDs, order, columns, uniqueness and finite values.
- Save model/config/version provenance and a local checksum.

## Release rule
No model-performance claim, clinical interpretation, merge to main, or public release of restricted data until the relevant evidence is available and reviewed.
