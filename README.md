# How much of an LLM threat-model score is the judge?

A study of evaluator dependence in automated scoring of language-model threat models, using one fictional multi-tenant AI inference service on Amazon EKS.

**Paper:** `paper/paper_v6.pdf` (Markdown source: `paper/paper_v6.md`). Version 5 (`paper/paper_v5.*`) is kept for reference.

## Main findings
- The same generated threat models score differently under the two judges: Qwen3-Next 80B-A3B and Mistral Pixtral Large. Judge agreement ranged from Jaccard 0.37 to 0.72.
- The auditor, Claude Sonnet 4.6, rejected 41% of the matches the judges recorded. The four generation models (Amazon Nova Pro, DeepSeek V3.2, NVIDIA Nemotron Super 120B and Google Gemma 3 27B) were ranked in the same order under both judges, but the scores differed between the judges.
- Against one reviewer's labels on a weighted sample of 97 findings (3 of 100 sampled findings were labelled uncertain and excluded), the audit (Claude Sonnet 4.6) removed most false matches (5% and 3% of reviewer-rejected findings remained matched) but left about 60% of reviewer-matched findings uncounted, against 34% to 37% before the audit.
- Asking models to quote architecture evidence did not change recall detectably.

## Contents
- `paper/`: the paper, PDF and Markdown, with figures.
- `analysis/human_agreement.py`: compares human labels with each judge, raw and audited. It reads two private files, the completed review sheet and the sampling key, which are not published. The script documents its inputs and outputs.
- `analysis/human_agreement_summary.csv`: the script's output.
- `analysis/reference_sensitivity.py` and `analysis/reference_sensitivity_summary.csv`: the share of existing matches that rely on the items the reviewer edited (63% of audited judge matches; 31 of the reviewer's 44 matches). It reads the private audit file, so it cannot be rerun from this repository alone. This is not a v1 score.
- `reference_findings/`: reference set v0 (used for the scored results) and v1 (the reviewer's edited version, with recorded decisions and reasons). v1 has not been scored.
- `architectures/scenario_A.md`: the fictional architecture description the models received.
- `results/`: aggregated summaries and intervals.

## Not published
Raw model responses, raw judge and auditor responses, per-finding audit records, the sampling key, and the reviewer's notes on individual findings. These are held privately.

## Limits
- One architecture; four or five repetitions per cell.
- Human labels come from one reviewer, who is also the study's author. The reviewer edited reference items and matched findings to them, so part of the agreement may reflect those edits. There is no second coder, so inter-rater agreement is not reported.
- The scored results use reference v0. The reviewer's edits (v1) have not been scored.
- The protocol was amended after some scores were computed, so the study is exploratory.

## Licence
- Paper, data, reference sets, results and other documents: Creative Commons Attribution 4.0 International (`LICENSE`).
- The analysis scripts (`analysis/*.py`): MIT (`LICENSE-MIT.txt`).

Copyright 2026 Adewale Emmanuel Ayeni-Bepo.

## Future work

See the [proposed future work](FUTURE_WORK.md) for staged follow-up and evidence boundaries.
