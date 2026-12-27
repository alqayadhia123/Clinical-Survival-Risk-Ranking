# Competition compliance checklist

Competition: [Novartis - Breast Cancer Progression Prediction](https://www.kaggle.com/competitions/novartis-breastcancer/)
Sponsor: Novartis Pharma GmbH

This checklist incorporates the competition-rule summary supplied by the project owner on 2026-12-28. It is an operational project note, not a substitute for the live Kaggle rules. Re-check the official rules and Terms of Use before team changes, external-data use, submissions, and any public release because the host may amend requirements.

## Participation and submission limits

- Maximum three submissions per day.
- Up to two submissions may be selected as final submissions for private leaderboard evaluation.
- A team may contain no more than five members, subject to the host's merge conditions and deadlines.
- Do not use multiple accounts or submit from multiple accounts.
- Keep competition code and data sharing within the registered team and permitted Kaggle competition/forum channels. Do not privately share competition code or data outside the team.

## Data, labels, models, and tools

- Competition data is restricted to the competition and Kaggle forums as specified by the rules. Do not republish it, redistribute it, or attempt to re-identify patients.
- External data and models may be used only where the host permits them and where they satisfy the applicable public-availability or reasonableness standard. Record each source, license, access date, and transformation in a provenance manifest.
- Manual labeling or human prediction of validation/test records is prohibited.
- Automated machine-learning tools are allowed only when the operator has the required license.
- Do not place raw competition data, patient-level rows, identifiers, labels, validation/test predictions, or restricted artifacts in this public repository.

## Submission controls

Before any Kaggle submission:
1. Generate the submission from a reproducible run in the authorized account/team environment.
2. Record code commit, configuration, data input identity/checksum in a private local manifest, software versions, seed, and output checksum.
3. Verify exact test-row count, ID coverage/order, required columns, finite predictions, and file format against the current competition template.
4. Confirm no manual labels, human test predictions, prohibited external sources, or unauthorized data transfers were used.
5. Track the daily submission count and reserve final-submission selection for the Submissions tab. Do not exceed three daily submissions or two final selections.

## Prize, IP, and winner obligations

The owner-supplied summary states a total prize pool of USD 50,000: first USD 12,000, second USD 10,000, third USD 8,000, and places 4–7 USD 5,000 each. Prize eligibility remains subject to the official rules, sanctions/residency restrictions, tax compliance, and any required healthcare-professional review.

The summary states that a winner grants Novartis Pharma GmbH a non-exclusive license and must provide reproducible training/inference code and execution environment, while disclosing third-party component and model licenses. Confirm exact legal wording in the live rules before relying on this summary.

## Governing law

The supplied summary identifies German federal law and courts in Nuremberg for claims related to the rules, subject to mandatory applicable rights. Refer to the official rules for the controlling clause.

## Engineering implications for this repository

- Keep the repository code-only and public-safe; all restricted data remains in the authorized Kaggle environment or approved private storage.
- Keep source and model provenance in machine-readable manifests, but never include private data identifiers or patient-level material in public manifests.
- Prefer deterministic, scriptable training and inference over notebook-only state.
- Add a pre-submission compliance review to every release checklist.
- Do not submit automatically. A human must approve each submission and choose final submissions.
