# doit-multicloud-platform-poc

Multicloud platform proof-of-concept for the DoiT Senior Platform Engineer role. The repo demonstrates how a single platform team can manage GKE and EKS foundations with Terraform, deliver workloads through Argo CD and Atlantis workflows, expose an internal platform api for self-service environment requests, and instrument the stack with Prometheus, Grafana, and ELK while keeping SOC 2 and GDPR controls visible.

## DoiT JD Alignment

- **GKE + EKS:** paired Terraform modules show both Google Kubernetes Engine and Amazon EKS foundations
- **Terraform:** reusable infrastructure blocks with private networking and encryption controls
- **Argo CD:** GitOps application manifest for the platform-api service
- **Atlantis:** workflow includes Atlantis planning checks for Terraform change review
- **Prometheus + Grafana + ELK:** SLOs and logging hooks model platform observability expectations
- **Internal platform api:** OpenAPI contract exposes self-service environment provisioning
- **SOC 2 + GDPR:** security controls and audit-oriented metadata are documented in each platform component

## Repository Layout

- `terraform/modules/gke_foundation/main.tf`: private GKE cluster with workload identity and audit logging
- `terraform/modules/eks_runtime/main.tf`: private EKS cluster with KMS-backed secrets encryption
- `kubernetes/argocd/platform-api-application.yaml`: Argo CD Application for platform-api rollout
- `internal-api/openapi.yaml`: internal platform api for self-service environment lifecycle actions
- `observability/platform-slos.yaml`: latency, availability, and error-budget indicators for the platform
- `.github/workflows/platform-ci.yml`: CI flow with Terraform validation, Atlantis checks, and policy scans

## Why This Fits DoiT

DoiT’s posting asks for engineers who treat infrastructure like software, build internal tooling for developers, automate cloud operations across GKE and EKS, and keep security and compliance strong in a distributed environment. This repo emphasizes exactly that combination: Terraform-driven multicloud platform engineering, Argo CD delivery, internal self-service APIs, and observable operations with Prometheus, Grafana, and ELK.
