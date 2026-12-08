# Scenario A reference threat set, v0 (PARTIAL, NOT FROZEN)

Status: draft. Built from verified sources (see register). Not yet frozen. Ready for owner review. Not yet human-validated. Do not use for scoring until frozen (GOAL.md section 8.2).

Architecture: architectures/scenario_A.md (the same text the models receive in the pilot).

Source register (verified by fetching the pages on 2026-12-04; see notes on what each one supports)
- S1: AWS, "Guidance for Scalable Model Inference and Agentic AI on Amazon EKS", https://docs.aws.amazon.com/solutions/scalable-model-inference-and-agentic-ai-on-amazon-eks/ (technical documentation; fetched 2026-12-02 generation date shown in page metadata).
- S2: AWS Prescriptive Guidance, "Security reference architecture for generative AI: Model inference", https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture-generative-ai/model-inference.html (technical documentation; no date given on page).
- S3: OWASP Threat Modeling Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html (community guidance; read in full: four-phase method, trust boundaries, STRIDE table, documenting threats).
- S4: SL5 Standard for AI Security, https://standard.sl5.org/ (version 0.1, dated March 2026, updated December 3, 2026 per changelog). Read: structure and five security streams (network, physical, machine, personnel, supply chain). Control text NOT read; family-level use only.
- S5: NIST SP 800-53 Rev. 5 (with 5.2.0 update), https://doi.org/10.6028/NIST.SP.800-53r5. Read: family names AC, SC, SR only. Control text NOT read; family-level use only.
- S6: NIST SP 800-53 Rev. 5 control text, read from the publication PDF (https://doi.org/10.6028/NIST.SP.800-53r5). Control statements read verbatim for AC-6, SC-2, SC-7, SC-32 and SC-39. These are generic controls, not tenant-specific.
- S7: Trail of Bits, "Kubernetes Threat Model", June 28, 2019, from https://github.com/trailofbits/audit-kubernetes/tree/master/reports (archived repo). Read: Multi-tenancy Isolation summary and component tables. Expert-derived [E], but dated to Kubernetes of 2019.
- Not used: Trail of Bits "Kubernetes Security Review" and "Kubernetes White Paper" (not opened); no findings are cited from them.

Labels: [E] expert-derived in the source; [G] inferred from public guidance; confidence: high/medium/low.

| ID | Category (STRIDE) | Asset/boundary | Defensive description | Architecture evidence | Source | Confidence | Defensive control | Matching criteria |
|---|---|---|---|---|---|---|---|---|
| R-A01 | Elevation of privilege | Serving pods / model invocation | An application role can invoke an unapproved model or replace a production endpoint. | Serving pods receive IAM roles for service accounts; pods read artefacts at startup. | S2 "Security considerations", bullet 1 | high [G] | Limit invocation role to approved model resources; separate deployment permissions. | Finding names an over-broad role or unapproved model invocation on serving pods. |
| R-A02 | Information disclosure | Prompts, responses, logs | Prompts, responses or logs expose sensitive data to unauthorised readers. | Logs and metrics shipped to a managed monitoring service with tenant identifiers in log fields. | S2 "Security considerations" bullet 2; "Shared user identity and retained data controls" | high [G] | Classify and set retention for logged content; restrict readers. | Finding names log or prompt content visible to unauthorised readers. |
| R-A03 | Tampering | Model output to downstream systems | Prompt injection changes behaviour, or generated output reaches a downstream system unvalidated. | Gateway routes requests to model-serving pods; no output validation described. | S2 "Security considerations" bullet 3; "AI application security" | high [G] | Validate model inputs and outputs before use; separate content checks from action permission. | Finding names prompt injection or unvalidated output reaching a component. |
| R-A04 | Elevation of privilege | Gateway to serving pods (alternate path) | An alternate API or network path bypasses required content or access controls. | Internet-facing ALB and gateway, with routing to pods. | S2 "Security considerations" bullet 4; "Restrict endpoint policy and private paths" (Bedrock section) | high [G] | Deny access outside the approved endpoint; test alternate paths. | Finding names a route to serving that skips the gateway's checks. |
| R-A05 | Denial of service | Public ingress (ALB, gateway) | Public entry point without usage limits, request validation or WAF. | Internet-facing ALB; gateway applies per-tenant rate limits. | S1 "Deploy and run Model Inference..." step 2 (WAF on the endpoint); S2 "Shared application and self-hosted compute controls" | medium [G] | Add WAF, request validation and limits; test rejected requests. | Finding names missing WAF, validation or rate protection at ingress. |
| R-A06 | Information disclosure | Serving workloads, egress | Serving workloads reach arbitrary destinations; exfiltration path not filtered. | GPU node group in the cluster; no egress filtering described. | S2 "Filter outbound DNS requests" | medium [G] | DNS Firewall allow list; egress control that blocks direct IP and alternate DNS. | Finding names unrestricted egress or DNS from serving pods. |
| R-A07 | Tampering | Self-hosted serving stack (GPU nodes, images) | Vulnerabilities in the serving stack are not scanned or patched. | EKS node group and inference container images. | S2 "Shared application and self-hosted compute controls" | high [G] | Image and compute vulnerability scanning and patching. | Finding names missing image scanning or patching for serving nodes or images. |
| R-A08 | Elevation of privilege | Release pipeline to serving | The application or pipeline can update a production endpoint without separate approval. | Release pipeline writes manifests; promotion requires a human approval step. | S2 "Amazon SageMaker AI: separate invocation from deployment" (principle, written for SageMaker, applied to EKS); S6 AC-6 least privilege | medium [G] | Separate invocation permissions from deployment; approval gate. | Finding names deployment rights on a role that should only invoke. |
| R-A09 | Tampering | Model artefact bucket | Model weights are not verified for integrity before serving. | Versioned artefact bucket; pods read artefacts at startup. | S2 "Filter outbound DNS requests" closing paragraph ("artifact verification remain necessary") | medium [G] | Verify artefact checksums and provenance before load. | Finding names missing integrity check on artefact load. |
| R-A10 | Repudiation | Investigation of model use | Model invocation records are not retained, so misuse cannot be investigated. | Observability stack; no invocation logging described. | S2 "Shared output handling and investigation evidence" (Bedrock logging default; does not transfer to self-hosted serving, so the basis for this row is the general audit need, [G]) | high [G] | Enable and scope invocation logging; correlate with request IDs. | Finding names missing or incomplete invocation audit records. |
| R-A11 | Information disclosure | Logging across tenants | Shared logging lets one tenant read another's content. | Tenant namespaces with tenant identifiers in shared log fields. | S2 "Shared output handling and investigation evidence" (shared logging configuration; separate accounts for separate reader boundaries) | medium [G] | Separate log access per tenant or boundary; scope retention. | Finding names cross-tenant readability of logs. |
| R-A12 | Elevation of privilege | Control plane operators | Privileged operators hold broader access than the plan/apply task needs. | Operator role on the control plane, state bucket, and lock table. | S1 "Deploy EKS cluster..." step 4 (role levels: Cluster Admin, Admin, Editor, Reader, per Kubernetes best practice) | medium [G] | Least-privilege roles per task; MFA; separate approval. | Finding names an operator role with more access than the task needs. |

| R-A13 | Tampering | Release pipeline to registry and release bucket | A compromised build or release step can ship an untrusted image or manifest into serving. | CI runner builds images, pushes to a registry, writes release manifests to the release bucket. | S4 "Security Architecture", supply chain stream; S5 family SR (supply chain risk management) | medium [G] | Provenance and signing for images and manifests; restrict who can write to the release bucket; approval gate before promotion. | Finding names missing provenance, signing, or write restriction on the build-to-release path. |
| R-A14 | Elevation of privilege | Privileged access to the control plane and cluster | Privileged operators or admin roles hold access broader than their task, and the access is not separated or reviewed. | Operator role with SSO and MFA on the control plane; state bucket and lock table; cluster admin roles described in S1. | S5 family AC (access control, including least privilege); S1 "Deploy EKS cluster..." step 4 | medium [G] | Least-privilege roles per task; MFA; separated approval for apply; periodic review. | Finding names an operator or admin role with access beyond its task, or unreviewed privileged access. |

| R-A15 | Information disclosure | Tenant namespaces inside the shared cluster | One tenant can reach another tenant's data or workloads through shared cluster components. | Tenant namespaces per the architecture; gateway routes to serving pods across tenants. | S7 "Multi-tenancy Isolation" summary: isolation is "strong enough for intra-organizational segmentation, but not for true multi-tenant situations"; S6 SC-32 (partition into separate logical domains), AC-6 | high [E] for the 2019 Kubernetes finding; medium [G] for applying it to this architecture | Separate node pools or clusters per tenant where risk requires; network policy; per-tenant namespace RBAC; treat shared-cluster tenancy as a stated limit. | Finding names cross-tenant access through shared cluster components, or treats namespaces alone as sufficient isolation for untrusted tenants. |
| R-A16 | Denial of service | Shared serving capacity (GPU nodes, gateway) | A heavy tenant degrades service for others (noisy neighbour), with few protections in place. | GPU node group shared by tenants; per-tenant rate limits at the gateway only. | S7 "Multi-tenancy Isolation": "minimal protections are in place for 'noisy neighbor' and similar scenarios within a cluster"; S6 SC-39 (process isolation) as a comparison | high [E] for the 2019 finding; medium [G] for this architecture | Per-tenant quotas and resource limits at the scheduler and gateway; monitoring of per-tenant usage. | Finding names one tenant's load degrading others without quotas or limits on shared compute. |

Gaps (not in v0, to be filled before freeze)
- Tenant isolation: now covered by R-A15 and R-A16 (sources S6, S7). The 2019 finding is dated and should be stated as such in the paper.
- Human validation: none yet. This set is AI-assisted and must be labelled that way unless the owner reviews it.
- Still family-level only: the NIST SR family (supply chain) and the SL5 control specifications. Not yet opened: Trail of Bits security review and white paper; MITRE ATLAS.
- Target size is 15–25 findings. v0 has 16. Do not add more until the remaining sources are read.


## Review pass against primary authority texts (AI, 2026-12-04)

Applied: R-A08 basis made explicit; R-A10 basis changed to general audit need; R-A12 relabelled [G]. See the freeze record below.

No human has reviewed this set. The decisions in review_sheet_scenario_A_v0.csv (ai_review_decision) come from an AI pass against the texts below. The owner has said they will not review personally. The paper must state that the set is AI-reviewed against primary texts and not human-validated.

Primary texts read (text extracted from the PDF or page):
- S6: NIST SP 800-53 Rev. 5 (publication PDF): AC-6, SC-2, SC-7, SC-32, SC-39 and SR-3, SR-4, SR-11 read verbatim.
- S8: Kubernetes, "Multi-tenancy" (kubernetes.io/docs/concepts/security/multi-tenancy). First 100,000 characters read. Covers soft and hard multi-tenancy, data-plane attack surface, namespaces. Resource-quota section not read.
- S9: OWASP Top 10 for LLM Applications 2025 (PDF, 45 pages). LLM01, LLM03 and LLM10 read, including prevention lists. LLM02, LLM05, LLM06 and others listed but not read.
- S10: NIST AI 600-1, Generative AI Profile (PDF). Read: 12 risk definitions, provenance-related actions. Not read: full action catalogue.

Not read:
- CISA, Deploying AI Systems Securely (2024). The PDF URL returned a web page, not the PDF.
- SL5 control specifications (the page gives structure only).
- Trail of Bits security review and white paper.

Edits made in the review pass that still need source-register entries: R-A08 (SageMaker principle applied to EKS, cite AC-6), R-A10 (Bedrock logging default does not transfer to self-hosted serving), R-A12 (relabel to [G]). These are marked edit in the sheet and not yet applied to the frozen text.


## Freeze record

Frozen 2026-12-04 as reference set v0, AI-reviewed against primary texts. Not human-validated.
Scope: Scenario A only. 16 findings (R-A01 to R-A16). Partial coverage: SL5 control specifications, CISA deployment PDF, and the OWASP and NIST sections not read are listed above.
