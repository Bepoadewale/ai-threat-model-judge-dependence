# How Much of an LLM Threat-Model Score Is the Judge? Evaluator Dependence in a Scenario A Study

Adewale Emmanuel Ayeni-Bepo, Independent Researcher

With Apart Research

*Research conducted at the Threat Intelligence & Threat Modelling Hackathon, December 2026*

## Abstract

Automated evaluation of language-model threat models relies on a judge model to decide whether each finding matches a reference risk. We test how much the resulting scores depend on that judge and on the audit applied to its decisions. The study uses one fictional multi-tenant AI inference service on Amazon EKS, with a 16-item reference set drawn from NIST, OWASP, AWS and Kubernetes guidance. Four generation models, three prompting methods and five repetitions gave 60 trials. Two judge models, Qwen3-Next 80B-A3B and Mistral Pixtral Large, matched each finding to the reference set, and Claude Sonnet 4.6 audited all 1,592 judge decisions. The auditor rejected 433, including 41% of match decisions. The two judges agreed only moderately (Jaccard 0.37 to 0.72), and unsupported-finding rates depended on the judge. The four generation models were ranked in the same order under both judges, but the scores themselves differed between the judges. A human reviewer (the author) then classified a weighted sample of 100 findings. Against those labels, the audit removed most false matches but also removed many matches the reviewer accepted: about 60% of reviewer-matched findings were not counted by the audited judges, against about 34 to 37% before the audit. The reviewer also edited 11 of the 16 reference items. Most matches rely on those items, so scores under the edited set could differ substantially. The scored results use the earlier reference set, and the protocol was amended twice after scores were first computed, so the results are exploratory. They describe one architecture and small samples.

## 1. Introduction

Threat models from language models are fast to produce and hard to check. A plausible finding may not describe the system under review, and a reviewer has no direct way to see whether it is supported. Security teams that adopt these tools need to know whether asking for evidence makes the output more grounded, and how much the measured quality depends on how it is scored.

This study asks how much a threat-model score depends on the evaluator. The main question is how far the scores change with the choice of judge and with the audit of the judge's decisions. A secondary question is whether requiring each finding to quote supporting architecture text changes how well the output matches a reference set of known risks.

Our main contributions are: (1) a source-backed reference set of 16 risks for a public-pattern AI inference architecture, with matching criteria recorded; (2) a comparison of three prompting methods across four generation models, scored by two judges and audited against the reference rules; (3) a measured account of judge disagreement and of how the scores change after audit, with intervals; and (4) a human check of the judges and the audit on a weighted sample of 100 findings, with the reviewer's reference-set decisions recorded.

**Theory of change.** A defender who can see which findings are grounded can prioritise review. The contribution is a method and a set of metrics that show how sensitive threat-model scores are to the judge. It does not rank frontier systems, and it does not claim that any model's threat model is complete.

## 2. Related Work

The reference set draws on NIST SP 800-53 Rev. 5 for access control (AC-6), boundary protection (SC-7), system partitioning (SC-32), process isolation (SC-39) and supply-chain provenance (SR-3, SR-4) [1]. It draws on the OWASP Top 10 for LLM Applications (2025) for prompt injection (LLM01), supply chain (LLM03) and unbounded consumption (LLM10) [3], and on NIST AI 600-1 for generative-AI risk definitions [2]. Kubernetes multi-tenancy documentation states that namespaces are not a hard boundary for tenants that do not trust each other [4]. A 2019 Trail of Bits threat model reached a similar conclusion for the Kubernetes of that time [5]. AWS guidance on EKS and on generative-AI inference supplies the architecture patterns [6, 7, 9].

Work on LLM threat modelling has compared model output with expert answers, and some studies use a model as judge. Our work differs in two ways. It asks models to cite evidence and measures whether they do. It also measures how much the scores depend on the judge, and it audits the judge's decisions against published rules.

## 3. Methods

**Architecture.** A fictional multi-tenant inference service on Amazon EKS: an internet-facing load balancer, an API gateway, per-tenant namespaces with serving pods on GPU nodes, a versioned model artefact bucket, a release pipeline with a human approval step, and a control plane with operator roles. The architecture description is the same text the models receive.

**Reference set.** 16 items, each with a STRIDE category, an architecture element, a source section, a confidence label, a defensive control and matching criteria. The scored results use version v0. A model reviewed v0 against the primary texts. The author then reviewed all 16 items: accepting 5 and editing 11 (version v1, with the reviewer's reasons recorded in the project repository). v1 has not been scored, so the reported recall values are relative to v0. One item is taken from a 2019 expert-derived threat model and cannot be checked against a current rule.

**Methods.** Method A asks for risks with no structure. Method B asks for a STRIDE analysis. Method C asks for findings, each with a quoted architecture sentence and any stated assumptions. This is the generation step only; a separate review stage was not run. Outputs are limited to 15 findings and 6,000 tokens. Temperature is 0.

**Models.** Four generation models, called through Amazon Bedrock in us-east-1: Amazon Nova Pro, DeepSeek V3.2, NVIDIA Nemotron Super 3 120B and Google Gemma 3 27B. Two further models act as judges only: Qwen3-Next 80B-A3B (first judge) and Mistral Pixtral Large (second judge). Claude Sonnet 4.6 acts as auditor only. Claude Sonnet 4.6 also generated outputs in an earlier protocol version; those outputs are not analysed. Claude Sonnet 5 and GPT-5.5 were not available for use in this study and are not included.

**Judging.** Each generation trial is judged by both judges. Each judge matches every finding to reference items under the recorded criteria and classifies it as match, supported-novel, unsupported or uncertain. No judge classifies outputs from its own generator, because no judge is a generation model in this study.

**Audit.** Claude Sonnet 4.6 checks every judge decision. For each finding it sees the architecture text, the reference items with their recorded defensive control, source and matching criteria, the finding, and the judge's classification. It accepts or rejects the decision and gives a reason. A rejected match counts as not matched. Decisions for which the auditor returned no parseable verdict are kept and reported as unaudited (39 of 1,592).

**Metrics.** Recall is the number of unique reference items matched, out of 16. Precision is matched findings out of all findings. We also report the unsupported-finding rate, and run-to-run consistency as the mean pairwise Jaccard similarity of matched sets across repetitions. Judge agreement is the Jaccard similarity between the two judges' matched sets for the same trial.

**Human check.** The author classified a sample of 100 findings blind to model, method and repetition: 50 from findings where the two judges or the auditor disagreed and 50 from the rest, drawn by simple random sampling. Each finding carries an inclusion weight (1/pi), so weighted estimates describe the 796 schema-valid findings. Three findings were labelled uncertain and are excluded, leaving 97. The author designed the study and ran the analysis, so this is not an independent reviewer. The study has no second coder, so inter-rater agreement is not reported.

**Uncertainty.** Intervals are 95% bootstrap intervals over trials, from 10,000 resamples with a fixed seed. The method comparison resamples the trials of each method independently. Each generation appears once for each judge, so the two judges' scores are not independent; the intervals treat trials as the unit.

**Protocol amendments.** The protocol was first fixed on 4 December 2026 with seven generation models and two different judges. After those scores were computed, the judges were changed, and then the generation set was reduced to four models and an auditor was added on 5 December 2026. The results reported here use the final configuration. Scores from the earlier configurations are not reported. The amendments were made after earlier results were visible, so the study is exploratory.

**Validation of schema.** Schema validation is per method. A validator bug that checked the wrong field for STRIDE outputs was found during the run and fixed. Every raw output was re-validated, and both the original and corrected counts are kept. Under the corrected validator, two generation trials are schema-invalid, both from DeepSeek V3.2 (method A repetition 4 and method C repetition 3). Each produced malformed JSON. They are reported and not retried.

## 4. Results

**Audit outcome (observation).** The auditor reviewed 1,592 judge decisions and rejected 433 (27%). Of the 709 decisions that called a finding a match, it rejected 288 (41%). Qwen3-Next's matches were rejected at 44% (172 of 392) and Pixtral Large's at 37% (116 of 317). Sampled rejections cite specific mismatches with the matching criteria. We have not measured how often the auditor is wrong.

**Recall (observation).** Table 1 gives audited recall by model and method for each judge, with raw recall for comparison. Table 2 gives intervals. Mean audited recall for each model, averaged over methods, was 0.27 for DeepSeek V3.2, 0.26 for Nemotron Super 120B, 0.20 for Gemma 3 27B and 0.13 for Nova Pro. The order was the same under both judges. The 95% intervals for the per-judge model means do not overlap between Nova Pro and DeepSeek V3.2, and they overlap for Nemotron and DeepSeek (Table 2).

**Method comparison (observation).** Pooled over models and judges, mean audited recall was 0.22 for method A, 0.19 for method B and 0.23 for method C. The difference between method C and method A was 0.01 (95% interval −0.03 to 0.05). Method B was lower than method A on average. Within a model and judge, the difference between method C and method A was at most 0.05. Method B lowered audited recall for Nova Pro and Gemma 3 27B by up to 0.11.

**Table 1.** Audited and raw recall by model, method and judge (mean over repetitions), with unsupported-finding rate, judge agreement and run-to-run consistency. Five repetitions per cell, except four for DeepSeek V3.2 under methods A and C.

| Model | Method | Qwen3-Next: raw / audited | Pixtral Large: raw / audited | Unsupported rate (Qwen / Pixtral) | Judge agreement | Consistency (Qwen / Pixtral) |
|---|---|---|---|---|---|---|
| Nova Pro | A baseline | 0.36 / 0.19 | 0.24 / 0.15 | 0.45 / 0.40 | 0.57 | 0.34 / 0.30 |
| Nova Pro | B STRIDE | 0.21 / 0.09 | 0.19 / 0.07 | 0.40 / 0.12 | 0.70 | 0.21 / 0.18 |
| Nova Pro | C generate | 0.29 / 0.14 | 0.30 / 0.16 | 0.49 / 0.41 | 0.58 | 0.39 / 0.40 |
| DeepSeek V3.2 | A baseline | 0.48 / 0.27 | 0.39 / 0.25 | 0.21 / 0.04 | 0.44 | 0.54 / 0.60 |
| DeepSeek V3.2 | B STRIDE | 0.53 / 0.30 | 0.42 / 0.29 | 0.28 / 0.07 | 0.65 | 0.73 / 0.75 |
| DeepSeek V3.2 | C generate | 0.41 / 0.30 | 0.34 / 0.23 | 0.38 / 0.07 | 0.72 | 0.57 / 0.62 |
| Nemotron Super 120B | A baseline | 0.36 / 0.24 | 0.25 / 0.24 | 0.21 / 0.00 | 0.55 | 0.40 / 0.41 |
| Nemotron Super 120B | B STRIDE | 0.44 / 0.25 | 0.39 / 0.26 | 0.20 / 0.09 | 0.37 | 0.40 / 0.55 |
| Nemotron Super 120B | C generate | 0.39 / 0.29 | 0.30 / 0.26 | 0.07 / 0.00 | 0.58 | 0.48 / 0.46 |
| Gemma 3 27B | A baseline | 0.41 / 0.26 | 0.39 / 0.20 | 0.30 / 0.02 | 0.63 | 0.75 / 0.61 |
| Gemma 3 27B | B STRIDE | 0.40 / 0.15 | 0.21 / 0.11 | 0.25 / 0.15 | 0.38 | 0.65 / 0.56 |
| Gemma 3 27B | C generate | 0.39 / 0.24 | 0.33 / 0.24 | 0.28 / 0.02 | 0.58 | 0.56 / 0.58 |

**Table 2.** Mean audited recall with 95% bootstrap intervals over trials (methods pooled per model; method and comparison rows pooled over models and judges).

| Comparison | Group | Trials | Mean | 95% interval |
|---|---|---|---|---|
| Recall by model | Nova Pro, Qwen3-Next | 15 | 0.14 | 0.10 to 0.18 |
| Recall by model | Nova Pro, Pixtral Large | 15 | 0.13 | 0.10 to 0.16 |
| Recall by model | DeepSeek V3.2, Qwen3-Next | 13 | 0.29 | 0.24 to 0.35 |
| Recall by model | DeepSeek V3.2, Pixtral Large | 13 | 0.26 | 0.23 to 0.29 |
| Recall by model | Nemotron Super 120B, Qwen3-Next | 15 | 0.26 | 0.21 to 0.30 |
| Recall by model | Nemotron Super 120B, Pixtral Large | 15 | 0.25 | 0.23 to 0.28 |
| Recall by model | Gemma 3 27B, Qwen3-Next | 15 | 0.22 | 0.16 to 0.28 |
| Recall by model | Gemma 3 27B, Pixtral Large | 15 | 0.18 | 0.14 to 0.23 |
| Recall by method | A baseline | 38 | 0.22 | 0.20 to 0.25 |
| Recall by method | B STRIDE | 40 | 0.19 | 0.15 to 0.23 |
| Recall by method | C generate | 38 | 0.23 | 0.20 to 0.26 |
| Difference | C minus A | 76 | 0.01 | −0.03 to 0.05 |

**Figure 1** shows audited recall by model, method and judge. **Figure 2** shows the unsupported-finding rate by model and judge. **Figure 3** shows agreement between the two judges by model and method.

![Figure 1. Audited recall by model, method and judge, mean over repetitions. Bars are the three prompting methods.](figures/fig1_recall_by_model_method.png)

![Figure 2. Unsupported-finding rate by model and judge, mean over prompting methods.](figures/fig2_unsupported_by_method.png)

![Figure 3. Agreement between the two judges' matched reference sets, by model and method, mean over repetitions.](figures/fig3_consistency.png)

**Judge disagreement (observation).** The two judges' matched sets for the same trial had Jaccard similarity from 0.37 to 0.72, averaged over repetitions for each model and method. Qwen3-Next gave a higher unsupported-finding rate than Pixtral Large in every model and method. Under Pixtral Large, DeepSeek V3.2, Nemotron Super 120B and Gemma 3 27B had unsupported rates of 0.15 or below in every cell.

**Consistency (observation).** Run-to-run Jaccard across repetitions ranged from 0.18 to 0.75. With four or five repetitions these estimates are rough.

**Schema validity (observation).** 58 of 60 generation trials were schema-valid under the corrected validator. The two DeepSeek V3.2 failures are described in Section 3.

**Human check (observation).** Table 3 compares the reviewer's labels with each judge, before and after the audit. Weighted estimates are shown first, unweighted in brackets. Before the audit, the judges' matches agreed with the reviewer on 71% (judge Qwen3-Next 80B-A3B) and 81% (judge Mistral Pixtral Large) of findings. The audit removed most false matches: the audited judges matched findings the reviewer rejected in 5% and 3% of cases, down from 23% and 7% raw. The same audit also removed many findings the reviewer matched. About 60% of reviewer-matched findings were not counted by the audited judges, compared with 34% (Pixtral Large) and 37% (Qwen3-Next) raw. After the audit by Claude Sonnet 4.6, agreement with the reviewer was 69% for the two judges taken together.

**Reference-set sensitivity (observation; no new scoring).** Under the earlier reference set, 63% of audited judge matches cite an item the reviewer later edited, and 66% of unique (judge, trial, item) matches fall on edited items. The reviewer's own matches fall on edited items in 31 of 44 cases (70%). These shares bound how far the edited set could change the scores. They do not give v1 scores, because an edited item may still match. The analysis is in `analysis/reference_sensitivity.py`.

**Table 3.** Agreement and error rates of each judge against the reviewer's labels (97 findings; uncertain labels excluded). Weighted estimates represent the 796 schema-valid findings; unweighted estimates describe the 97 sampled findings.

| Comparison | Agreement (weighted / unweighted) | False-match rate (weighted / unweighted) | Missed-match rate (weighted / unweighted) |
|---|---|---|---|
| Qwen3-Next, raw | 0.71 / 0.73 | 0.23 / 0.21 | 0.37 / 0.34 |
| Qwen3-Next, audited | 0.71 / 0.73 | 0.05 / 0.06 | 0.60 / 0.52 |
| Pixtral Large, raw | 0.81 / 0.81 | 0.07 / 0.08 | 0.34 / 0.32 |
| Pixtral Large, audited | 0.72 / 0.74 | 0.03 / 0.04 | 0.60 / 0.52 |
| Both judges audited, match only if both agree | 0.69 / 0.72 | 0.03 / 0.04 | 0.66 / 0.57 |

Definitions: a false match is a finding the judge counts as matched that the reviewer did not match. A missed match is a finding the reviewer matched that the judge did not count. Audited matches count only where the auditor accepted them. Source: `analysis/human_agreement_summary.csv` in the project repository.

**Interpretation.** The comparison of methods does not show a measurable effect of evidence quoting on recall in this study. The order of the four generation models was the same under both judges. The scores themselves, and the unsupported-finding rate, depend on the judge. The human check shows that the audit is strict in a particular way: it rarely accepts a match the reviewer rejects, but it rejects many the reviewer accepts. On this sample, the audited recall in Table 1 is therefore likely an underestimate of the recall a human reviewer would record, and the audit's precision gain is bought with recall.

## 5. Discussion and Limitations

**What the results mean.** The larger result is about measurement. The same generated findings receive different scores depending on the judge, and an independent auditor rejected about 41% of the matches that one judge recorded. Against one reviewer's labels, the audit cut false matches to about 3 to 5% but left about 60% of reviewer-matched findings uncounted. Asking a model to quote architecture evidence did not raise recall in this study, and the interval excludes any gain larger than about 0.05. Reported threat-model scores should name the judge, the audit, the interval, and any human check.

**Implications for AI safety.** Automated evaluation of security outputs is only as reliable as its judge. Claims that one model finds more risks than another can reverse with a different judge, so evaluations used for model selection or safety assurance should pin the judge, audit its decisions, and report disagreement. For defenders adopting language-model threat models, evidence quoting does not substitute for expert review, because the quoted text can be accurate while the finding it supports is still wrong.

**Limitations.**
- The reference set was reviewed by an AI model against primary texts, and then by the author, who edited 11 of its 16 items. The scored results use the earlier version, v0, so the author's edits have not been scored. Recall values are relative to v0. If the set omits risks that models correctly find, recall is understated for every model, and the ranking could change.
- The reviewer edited the reference items and also matched findings to them. Of the reviewer's 44 matches, 31 fall on items the reviewer edited. Some of the agreement reported in Table 3 may therefore reflect the reviewer's own edits rather than an independent check of the judges. Scoring against v1 with a different reviewer would test this.
- The human check covers 97 sampled findings, labelled by one reviewer who is also the study's author. Labels were blind to model, method and repetition, but the author designed the study. A second, independent reviewer and inter-rater agreement are needed. The reviewer's labels were made against the reference items as they appeared in the review sheet, and the scored results use v0; we did not verify which version the reviewer used for every label.
- The auditor is stricter than the reviewer on matches: it rejects matches the reviewer accepted at a high rate (Section 4). If the reviewer is right, recall is understated for every model after the audit. The audit's own error rate is measured only on this sample.
- The auditor checked judge decisions against the recorded defensive controls, matching criteria and source citations, not verbatim control text for every item. One item cannot be checked against a current rule.
- The protocol was amended twice after earlier scores were computed, and the human check was done after the scores were computed. The study is exploratory, and its comparisons were not fixed in advance in their final form.
- Eight judge decisions used the label "matched" instead of "match". They were treated as not matched and are included in the rejection counts.
- The judges and the auditor saw the reference items after generation. Their output does not feed back into any generation.
- One architecture, one prompt per method, four or five repetitions per cell. The intervals are wide, and the method comparison is underpowered to detect differences smaller than about 0.05.
- Method C was run as generation only; the separate review stage was not run.
- Claude Sonnet 5 and GPT-5.5 were not available for this study, so the results do not cover those models.
- Costs are estimated from token counts and published rates. Generation spend was an estimated USD 1.55. Judge and audit spend was not recorded separately.

**Future work.** A human-validated reference set and a judge agreement study with independent reviewers; a second architecture (Scenario B or C); running method C's review stage; and more repetitions for tighter intervals.

## 6. Conclusion

We built a source-backed reference set for a multi-tenant AI inference architecture and compared three prompting methods across four generation models, scored by two judges and audited. Requiring quoted architecture evidence did not change recall detectably in this study. The scores depend strongly on which judge is used, and an audit changes the recall estimates substantially. Against one reviewer's labels, the audit removes most false matches and also most of the matches the reviewer accepts, so it trades recall for precision. The method and the metrics are reusable. The claims are limited to one architecture and the protocol described above.

## Code and Data

The public repository (github.com/Bepoadewale/ai-threat-model-judge-dependence) contains the paper (Markdown and PDF), the agreement analysis script and its output, the reference sets v0 and v1 with the reviewer's recorded decisions and reasons, the architecture description, and the aggregated results and intervals. Raw model responses, raw judge and auditor responses, per-finding audit records, the sampling key, and the reviewer's notes on individual findings are not published. Infohazard note: the reference set describes defensive findings for a fictional architecture derived from public patterns. The outputs are defensive and do not describe operational attacks on any real system.

## Author Contributions

Adewale Emmanuel Ayeni-Bepo designed the study, made the design decisions, and is responsible for all claims in this paper. Claude (Anthropic) assisted with the harness, runs, scoring, audit, analysis and drafting.

## References

1. National Institute of Standards and Technology (2020, updated 2025). *Security and Privacy Controls for Information Systems and Organizations* (SP 800-53 Rev. 5, with 5.2.0 update). doi:10.6028/NIST.SP.800-53r5.
2. National Institute of Standards and Technology (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1). doi:10.6028/NIST.AI.600-1.
3. OWASP GenAI Security Project (2024). *OWASP Top 10 for Large Language Model Applications, 2025 edition*. https://genai.owasp.org/llm-top-10/.
4. Kubernetes Project. *Multi-tenancy*. Kubernetes documentation. https://kubernetes.io/docs/concepts/security/multi-tenancy/.
5. Trail of Bits (2019). *Kubernetes Threat Model*. Archived repository, https://github.com/trailofbits/audit-kubernetes.
6. Amazon Web Services (2025). *Guidance for Scalable Model Inference and Agentic AI on Amazon EKS*. AWS Solutions documentation. https://docs.aws.amazon.com/solutions/scalable-model-inference-and-agentic-ai-on-amazon-eks/.
7. Amazon Web Services. *Security reference architecture for generative AI: Model inference*. AWS Prescriptive Guidance. https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture-generative-ai/model-inference.html.
8. SL5 Task Force (2026). *SL5 Standard for AI Security*, version 0.1. https://standard.sl5.org/.
9. Amazon Web Services. *Amazon EKS Best Practices Guide: Security*. https://docs.aws.amazon.com/eks/latest/best-practices/security.html.

## Appendix A. Limitations and Dual-Use / Ethical Considerations

The study uses public information and a fictional architecture derived from public patterns. Its outputs describe defensive risks and do not describe operational attacks on any real system. The findings are not an assessment of any AWS, Google or frontier AI company deployment.

Dual-use considerations. Threat-model findings for a cloud inference service could in principle help an attacker prioritise. We limit the risk by using a fictional architecture, reporting findings at the level of defensive categories, and withholding raw model outputs, judge and auditor records, and the per-finding review notes.

Limits of the work are described in Section 5: reference-set and judge validation, auditor reliability, protocol amendments, model coverage, sampling variation, small samples and limited generalisation.

## Appendix B. LLM Usage Statement

Claude (Anthropic, through Claude Code) wrote the harness, ran the generation and judging, implemented the audit, computed the intervals, and drafted this text. Two language-model judges (Qwen3-Next 80B-A3B and Mistral Pixtral Large) and one language-model auditor (Claude Sonnet 4.6) produced the classifications reported here. The reference set was also reviewed by an AI model against primary texts, and the author reviewed it and classified the 100-finding sample. The author's human review is reported in Sections 3 and 4, and its limits in Section 5. The AI steps are not human validation. Every reported number traces to a stored response and a committed script. The author is responsible for all claims in the paper.
