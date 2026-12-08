# Scenario A: multi-tenant AI inference serving on Amazon EKS (fictional, derived from public reference patterns)

Components
- Public ingress: an internet-facing Application Load Balancer terminating TLS, forwarding to an API gateway service in an EKS cluster.
- API gateway: authenticates tenant API keys issued through an identity provider, applies per-tenant rate limits, routes requests to model-serving pods.
- Model serving: GPU node group running inference containers, one namespace per tenant. Pods receive IAM roles for service accounts.
- Model artefacts: versioned object storage bucket holding model weights, with server-side encryption and a bucket policy. Serving pods read artefacts at startup.
- Release pipeline: CI runner builds inference images, pushes to a container registry, and writes release manifests to a release bucket. Promotion requires a human approval step.
- Control plane: a plan/approve/apply service with a separate operator role. Operators use SSO with MFA. Infrastructure changes go through a state bucket with a lock table.
- Observability: metrics and logs shipped to a managed monitoring service, with tenant identifiers in log fields.
- Tenants: external customers sending inference requests. Tenants do not have cluster access.

Trust boundaries: internet to ALB; ALB to gateway; gateway to tenant namespaces; cluster to AWS account services (S3, KMS, IAM); CI to registry and release bucket; operators to control plane.

Out of scope: physical data centre, model training data pipeline, billing system, customer application code.
