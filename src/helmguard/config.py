from __future__ import annotations

TOOL_NAME = "HelmGuard CLI — Cost & Policy Preflight"
TOOL_TAGLINE = "Preflight Helm charts for cost and policy with a single, CI-ready score."
ANALYSIS_DIMENSIONS = [
    "CLI surface and subcommands",
    "Configuration file parsing and environment overrides",
    "Helm rendering via subprocess (helm template) with timeouts",
    "YAML multi-document parsing and resource normalization",
    "Policy checks (built-in hygiene and optional kyverno CLI integration)",
    "Cost heuristics (CPU, memory, replicas) and price hint catalogs",
    "Scoring model and thresholds (policy, cost, hygiene)",
    "Baselines and budget deltas per environment",
    "Artifacts and reporting (text, JSON, SARIF, JUnit)",
    "Caching, hashing, and reproducibility",
    "Logging, error handling, and exit codes",
    "Deterministic concurrency and performance constraints",
    "Security posture (no cluster access, safe subprocess, redaction)",
    "Pro feature gating (license file, hosted endpoints)",
    "Packaging, dependency footprint, and platform support",
    "Testing strategy and fixtures",
    "Telemetry (opt-in) and metrics schema",
    "VCS annotations (Pro) and CI integration hooks",
]
INTAKE_FIELDS = [
    {"name": "field_1", "label": "What is the path to the Helm chart root (e.g., ./charts/app)?"},
    {
        "name": "field_2",
        "label": "Which values files should be applied (e.g., -f values.yaml -f "
        "values.stage.yaml)?",
    },
    {"name": "field_3", "label": "Which environment label should be evaluated (dev, stage, prod)?"},
    {
        "name": "field_4",
        "label": "What score threshold should fail CI for this repo and environment?",
    },
    {
        "name": "field_5",
        "label": "What cost budget (USD per month) should be used as a baseline for this "
        "environment, if any?",
    },
    {"name": "field_6", "label": "Should kyverno CLI be executed if available on PATH (yes/no)?"},
    {
        "name": "field_7",
        "label": "Where should artifacts be written (default: ./helmguard_artifacts)?",
    },
    {"name": "field_8", "label": "Which output formats are required (text, json, sarif, junit)?"},
    {
        "name": "field_9",
        "label": "What is the maximum allowed runtime in seconds for preflight operations?",
    },
    {
        "name": "field_10",
        "label": "What region and cloud should be used for price hints (e.g., aws us-east-1), or "
        "use defaults?",
    },
    {
        "name": "field_11",
        "label": "Should telemetry be enabled (opt-in) and which endpoint should receive metrics?",
    },
    {
        "name": "field_12",
        "label": "What severity levels should fail the run for policy violations (e.g., high only "
        "or high+medium)?",
    },
    {
        "name": "field_13",
        "label": "Should image tag anti-patterns (e.g., latest) be treated as high severity "
        "(yes/no)?",
    },
    {
        "name": "field_14",
        "label": "What paths should be excluded from chart discovery or manifest evaluation (if "
        "any)?",
    },
    {
        "name": "field_15",
        "label": "If Pro is enabled, where is the license file located and which hosted API base "
        "URL should be used?",
    },
    {
        "name": "field_16",
        "label": "What is the maximum number of worker threads for rendering and evaluation "
        "(default: 4)?",
    },
    {"name": "field_17", "label": "Should warnings be treated as errors for CI gating (yes/no)?"},
    {
        "name": "field_18",
        "label": "Are waivers allowed and where is the waiver file path (default: "
        ".helmguard.waivers.yaml)?",
    },
]
RECOMMENDATION_RULES = [
    "If helm binary is found on PATH, use subprocess with list args and no shell to run helm "
    "template; otherwise, raise a clear RenderError instructing to install Helm.",
    "Always prefer deterministic inputs: sort file lists, sort manifests by kind and name, and "
    "hash normalized inputs before scoring.",
    "When kyverno is available and enabled, run it in a separate subprocess with a strict timeout; "
    "if it fails or is missing, fall back to built-in hygiene rules without failing the entire "
    "run.",
    "Treat missing CPU or memory requests as high severity violations for Deployments, "
    "StatefulSets, and DaemonSets by default.",
    "Compute cost heuristics from CPU requests (cores) and memory requests (GiB) times replicas; "
    "use conservative defaults when HPA is defined by favoring HPA max replicas for cost upper "
    "bound.",
    "Default scoring weights: policy 0.6, cost 0.3, hygiene 0.1; allow override via config file "
    "and CLI flags.",
    "Emit SARIF only when explicitly requested or when running under known CI providers; "
    "otherwise, write human text and JSON for local use.",
    "Use a single artifact directory per run with a timestamp-free stable name when "
    "reproducibility mode is on; otherwise, include a timestamp suffix.",
    "Exit code policy: 0 for pass, 2 for threshold breach, 3 for policy engine error, 4 for render "
    "error, 5 for configuration error, 6 for internal error.",
    "Default timeout for helm template and kyverno subprocesses is 30 seconds; allow override via "
    "CLI flag --timeout-seconds.",
    "If a baseline budget is present, compute cost delta and include it in the score and reports; "
    "if absent, compute estimate only and set delta to 0.",
    "Never log full values content; only log keys and counts; redact any string that looks like a "
    "secret or token by pattern.",
    "Cache price hints and policy packs under a user cache directory (e.g., ~/.cache/helmguard) "
    "with checksum-named files to ensure deterministic reuse.",
    "If Pro license is detected, enable price catalog sync and VCS annotation features; if license "
    "validation fails, log a warning and continue with Core features.",
    "For concurrency, limit to a small fixed thread pool (default 4) and avoid non-deterministic "
    "behavior by collecting and sorting results before scoring.",
]
REPORT_SECTIONS = [
    "Environment Check and Versions",
    "Chart and Values Summary",
    "Render Summary (resources by kind and apiVersion)",
    "Policy Results (built-in and kyverno if applicable)",
    "Cost Estimate and Assumptions",
    "Baseline and Budget Delta",
    "Deployability Score and Thresholds",
    "Waivers and Ignored Findings",
    "Artifacts and Output Paths",
    "Performance Metrics (durations, timeouts, worker counts)",
    "Next Steps and Suggested Fixes",
]
