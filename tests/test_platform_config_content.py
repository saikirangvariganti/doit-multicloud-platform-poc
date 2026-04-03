from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_terraform_modules_cover_multicloud_controls():
    gke = (ROOT / "terraform/modules/gke_foundation/main.tf").read_text(encoding="utf-8")
    eks = (ROOT / "terraform/modules/eks_runtime/main.tf").read_text(encoding="utf-8")
    assert "google_container_cluster" in gke
    assert "private_cluster_config" in gke
    assert "aws_eks_cluster" in eks
    assert "kms_key_arn" in eks


def test_platform_api_and_observability_capture_self_service_focus():
    openapi = (ROOT / "internal-api/openapi.yaml").read_text(encoding="utf-8")
    slos = (ROOT / "observability/platform-slos.yaml").read_text(encoding="utf-8")
    argocd = (ROOT / "kubernetes/argocd/platform-api-application.yaml").read_text(encoding="utf-8")
    assert "/environments" in openapi
    assert "self-service" in openapi
    assert "latency:p95" in slos
    assert "error-budget" in slos
    assert "Application" in argocd
    assert "platform-api" in argocd
