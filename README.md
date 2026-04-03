# HelmGuard CLI — Cost & Policy Preflight

            Preflight Helm charts for cost and policy with a single, CI-ready score.

            ## Problem

            Kubernetes teams discover cost overruns, missing limits, or policy violations only after deployment because Helm values aren’t preflighted for cost and governance.

            ## Target User

            Platform engineers, DevOps teams, and FinOps leads managing Helm-based deployments

            ## Core Features

            - [Core] Helm chart parsing and rendering via libhelm (no cluster access): helmguard preflight -c ./chart -f values.yaml
- [Core] Resource hygiene checks: required requests/limits, replica sanity, HPA bounds, image tag anti-patterns (e.g., latest), env var size caps
- [Core] Basic monthly cost heuristics from CPU/Memory requests/limits and replicas using default public price hints
- [Core] Policy validation runner with embedded Kyverno CLI support and minimal starter policy set (limits, image tags, namespace, privilege)
- [Core] Single deployability score [0–100] with weighted components (policy pass, cost within threshold, hygiene) and exit codes for CI gating
- [Core] Outputs: human-readable summary, JSON, and SARIF; optional JUnit XML for CI test surfaces
- [Core] Config file (.helmguard.yml) with rule toggles, scoring weights, thresholds, and per-environment overrides
- [Core] Local cache for price hints and policy packs; offline mode with deterministic results
- [Core] CI-ready Docker/OCI image and zero-network execution for secure pipelines
- [Core] Ignore/waiver annotations with expiry and rationale; run reproducibility hash
- [Core] Concurrency to render/evaluate multiple charts/values in a monorepo
- [Pro] Regional cloud price catalogs (AWS/GCP/Azure) with SKU-level detail and historicals; periodic sync and pinning
- [Pro] OpenCost-calibrated simulation: import cluster cost factors (CPU/mem costs, amortized infra) to close the accuracy loop
- [Pro] Spot/on‑demand mixes and autoscaling envelope modeling (HPA min/max, PDB, bin packing assumptions)
- [Pro] Curated Kyverno/Rego policy packs (security, multi-tenancy, governance) with version pinning and quick updates
- [Pro] PR annotations/status checks for GitHub/GitLab/Bitbucket with budget delta and deployability score
- [Pro] Environment baselines/budgets and drift detection with allowlist/approval workflow
- [Pro] Team dashboard (hosted) for run history, trends, top cost drivers, and policy hotspots
- [Pro] SSO/SAML, role-based policy/baseline management, license key activation, audit logs
- [Enterprise] Self-hosted control plane, SCIM user provisioning, private catalog mirrors, offline licensing

            ## User Flow

            - Install: brew install helmguard (or download static binary / use oci image). Run helmguard version to verify.
- Initialize: helmguard init creates .helmguard.yml with default policies, scoring weights, and thresholds per env (dev/stage/prod).
- Local preflight: helmguard preflight -c ./charts/app -f values.yaml -e stage outputs violations, estimated monthly cost, budget delta, and a deployability score; exit code non-zero on threshold breach.
- CI integration: add a pipeline step using the OCI image; emit SARIF/JUnit; gate merges on score >= threshold and zero high-severity violations.
- Pro setup: helmguard auth login to HelmGuard Cloud; helmguard price sync --region us-east-1; helmguard opencost import --url https://opencost/api (calibrate model).
- Baselines: helmguard baseline set --env prod --monthly 5000 sets a budget; future runs compute cost deltas and trigger approvals if exceeded.
- Policy packs: helmguard policies add kyverno:security:v1 and enforce organization-wide policies with pinned versions.
- PR experience (Pro): on pull request, bot posts annotations with failing policies, cost diff vs main, and overall deployability score; required status checks block merges if failing.
- Team view (Pro SaaS): dashboards show run history, top offenders, time-to-fix, and accuracy vs post-deploy OpenCost; export CSV/JSON for FinOps.
- Remediation loop: suggested fixes with links to offending values and example patches; rerun preflight to validate before merge.

            ## Success Metrics

            - Time-to-first-preflight under 5 minutes for 90% of new users
- Median preflight runtime under 20 seconds for typical charts (<300 resources)
- ≥60% of installations run in CI within 14 days of first install
- ≥40% of PRs receive actionable annotations on first run (indicates detection value)
- Cost estimate median absolute error ≤10% vs OpenCost post-deploy for calibrated Pro orgs
- Reduction of post-deploy policy violations by 70% after 30 days in CI
- Conversion to Pro ≥8% of active orgs within 60 days
- Monthly retention (logo) ≥85% for Pro customers
- ≥50% of runs produce SARIF/JUnit artifacts consumed by CI or code hosts
- NPS ≥40 from platform/FinOps users after 90 days

            ## Deployment Target

            PyPI package (helmguard), GitHub Releases, and GHCR OCI image ghcr.io/<org>/helmguard

            ## Monetization

            - Strategy: MIT core lints values.yaml for resource limits, replicas, and basic cost heuristics; Pro adds cloud price catalogs, OpenCost-calibrated simulations, Kyverno/Rego policy packs, PR annotations, environment baselines, team dashboards, and SSO.
            - Pricing: Core (MIT): free. Pro CLI: $129/user/year (or $14/month/user billed monthly) includes local Pro features and priority email support. Team SaaS: $299/month includes 5 seats, 10 repos, and PR status checks; $29/month per additional seat; $49/month per additional 10 repos. Enterprise: $1,500/month (annual) includes self-hosted control plane, SSO/SAML, SCIM, private catalog mirrors, and premium support. Optional add-on: Curated policy pack bundle $49/month/org.
            - Projected MRR: $19,850
            - Gumroad / checkout link: add your sales link in `MONETIZATION.md`

            ## How To Support / Get Pro Version

        This repository ships under MIT for maximum adoption. The business model is open-core:
        the free version should stay genuinely useful, while the Pro version adds speed, automation,
        collaboration, and revenue-grade outputs.

        - Suggested Gumroad product name: `HelmGuard  — Cost & Policy Preflight - Operations Automation Toolkit Pro`
        - Monetization Readiness Score: `86/100`
        - Gumroad / Lemon Squeezy link: `https://your-store.example.com`
        - Stripe checkout link: `https://buy.stripe.com/your-checkout`
        - Contact for team plans: `founder@example.com`

        ### Suggested Pricing

        - Free MIT core
- One-time Pro license: $49
- Optional maintenance or automation subscription: $12/month

        ### Suggested Pro Features

        - Batch processing and multi-project scans
- Advanced exports and branded reports
- Automation hooks for CI, cron, or team workflows
- Policy packs, custom rules, or premium templates

        ### Upgrade Trigger

        Encourage upgrades when the user hits repeated usage, team workflows, exports, integrations,
        or wants automation beyond the MIT core.

        ### Value Positioning

        Sell the Pro tier as the fastest way to automate repeat audits, exports, and operational workflows.

            ## Monitoring

            This project can write lightweight anonymous local usage events to `usage.log`.
            Set `TOOLFORGE_ENABLE_USAGE_LOGGING=false` to disable it completely.
            ToolForge Swarm can ingest those events to improve future versions.

            ## License

            MIT
