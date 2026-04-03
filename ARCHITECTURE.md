# Architecture

            ## Summary

            HelmGuard is a CLI that preflights Helm charts and values for cost and policy, producing a deployability score, budget delta, and CI-friendly reports (text/JSON/SARIF). Core is an MIT linter with cost heuristics; Pro adds price-accurate simulation, curated policy packs, PR annotations, baselines, and team governance.

            ## Mermaid

            ```mermaid
            flowchart TD
  Dev[Dev/CI] --> CLI[HelmGuard CLI]
  CLI -->|render| Helm[Helm Renderer (libhelm)]
  CLI -->|validate| Policy[Policy Engine (Kyverno/Rego)]
  CLI -->|estimate| Cost[Cost Engine]
  Policy --> Packs[Policy Packs\n(Core basic / Pro curated)]
  Cost --> Catalog[Price Catalogs\n(Core defaults / Pro regional)]
  Cost -->|calibrate| OpenCost[(OpenCost Snapshot\noptional, Pro)]
  CLI -->|config| Config[.helmguard.yml]
  CLI -->|reports| Reports[Text / JSON / SARIF / JUnit]
  CLI -->|annotate| VCS[PR Annotations\n(Pro)]
  ProSaaS[(HelmGuard Cloud\nPro/Enterprise)] -.sync.-> Catalog
  CLI -.auth/lic.-> ProSaaS
  CLI -.metrics.-> ProSaaS
  Reports --> Gate[CI Gate / Status Checks]

            ```

            ## Decisions

            - Language: Go for native Helm library integration (helm.sh/helm/v3), static binaries, and strong ecosystem (Kyverno, OPA).
- Rendering: Prefer libhelm rendering (chartutil, action.Configuration) to avoid shelling to helm; deterministic mode with pinned chart dependencies.
- Policy engine: Integrate Kyverno via library/CLI wrapper; support optional OPA/Rego evaluation for advanced orgs.
- Cost engine: Pluggable calculators using normalized CPU/memory/storage/network; Core uses public defaults; Pro loads regional SKU catalogs and OpenCost calibration.
- Scoring: Weighted linear model (default: policy 60%, cost 30%, hygiene 10%); configurable in .helmguard.yml; deterministic scoring with hash over inputs.
- Outputs: JSON and SARIF v2.1.0; JUnit XML optional; human-readable table; stable JSON schema for machine parsing.
- Performance: Concurrent chart rendering and rule evaluation with worker pools; streaming result aggregation; soft timeouts to keep CI fast.
- Config layering: Global .helmguard.yml, repo-level override, and env-specific sections; environment flag -e resolves correct baseline and thresholds.
- Price catalogs: Pro catalogs fetched from signed, versioned endpoints; cached locally with checksum; pin catalog version per run for reproducibility.
- Calibration: Pro imports OpenCost factors via API token; stores a read-only snapshot per environment; never requires cluster access for evaluation.
- Security: No secrets logged; redact values; offline execution supported; minimal scopes for VCS annotations using repo-scoped tokens.
- Extensibility: Policy packs and calculators as versioned modules with semantic versioning; allow custom rules via local directories.
- Distribution: Homebrew/Scoop/apt/yum and OCI image; reproducible builds; SBOM generated; MIT for core with feature-gated Pro via license file.
- CI integrations: First-class GitHub Actions/GitLab templates; status checks and PR comments (Pro); SARIF upload for Code Scanning.
- Telemetry: Opt-in anonymous metrics in Core; Pro org-level telemetry with PII off by default; configurable export endpoints.
