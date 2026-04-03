from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_required_platform_files_exist():
    required = [
        "README.md",
        "terraform/modules/gke_foundation/main.tf",
        "terraform/modules/eks_runtime/main.tf",
        "kubernetes/argocd/platform-api-application.yaml",
        "internal-api/openapi.yaml",
        "observability/platform-slos.yaml",
        ".github/workflows/platform-ci.yml",
    ]
    missing = [path for path in required if not (ROOT / path).exists()]
    assert not missing, f"Missing required DoiT platform files: {missing}"


def test_readme_mentions_doit_jd_themes():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for keyword in [
        "GKE",
        "EKS",
        "Terraform",
        "Argo CD",
        "Atlantis",
        "Prometheus",
        "Grafana",
        "ELK",
        "internal platform api",
        "SOC 2",
        "GDPR",
    ]:
        assert keyword in readme, f"README missing JD keyword: {keyword}"
