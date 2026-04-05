# HelmGuard CLI — Cost & Policy Preflight

            Preflight cost and policy checks for Helm deployments

            ## Problem

            Kubernetes teams discover cost overruns, missing limits, or policy violations only after deployment because Helm values aren’t preflighted for cost and governance.

            ## Target User

            Platform engineers, DevOps teams, and FinOps leads managing Helm-based deployments

            ## Core Features

            - Lint Helm values.yaml for resource limits, replicas, and basic cost heuristics
- Estimate cost via OpenCost models and cloud price catalogs
- Run Kyverno CLI against rendered manifests
- Emit SARIF/PR comments based on analysis

            ## User Flow

            - User installs HelmGuard CLI
- User executes CLI command with Helm chart values
- Tool analyzes the values for cost and policy compliance
- Tool outputs a deployability score and budget impact delta
- Tool generates detailed reports or comments for further action

            ## Success Metrics

            - Increase in active users or significant user engagement
- Revenue from Pro feature subscriptions
- User-reported cost savings
- Positive feedback through user reviews and referrals

            ## Deployment Target

            Platform engineers, DevOps teams, and FinOps leads managing Helm-based deployments

            ## Free vs Pro

        The free MIT core in this repository is meant to stay genuinely useful. Anyone can run, modify, and share the
        open-source core that ships here.

        Free MIT core:
        - Basic local workflow and core recommendations
- Single-user usage of the main utility
- Starter templates and the public documentation

        Pro commercial layer:
        - Batch processing and multi-project scans
- Advanced exports and branded reports
- Automation hooks for CI, cron, or team workflows
- Policy packs, custom rules, or premium templates

        Plain-English rule:
        - The MIT license covers the free core in this repository.
        - Paid Pro features, separately distributed rule packs, premium templates, hosted services, managed automation,
          and license-gated add-ons are commercial offerings.
        - Commercial use of the Pro tier requires a valid license key or a paid purchase from your Gumroad or Stripe flow.

            ## Monetization

            - Strategy: MIT core lints values.yaml for resource limits, replicas, and basic cost heuristics; Pro adds cloud price catalogs, OpenCost-calibrated simulations, Kyverno/Rego policy packs, PR annotations, environment baselines, team dashboards, and SSO.
            - Pricing: $129/month or $1,299/year, with enterprise and add-on options
            - Projected MRR: $15,480
            - Gumroad / checkout link: `https://kilbyverse.gumroad.com/l/okike`

            ## How To Support / Get Pro Version

        This repository ships under MIT for maximum adoption. The business model is open-core:
        the free version should stay genuinely useful, while the Pro version adds speed, automation,
        collaboration, and revenue-grade outputs.

        Important:
        - The MIT license applies to the free core in this repository.
        - Any separately sold Pro features, license-gated automations, premium templates, managed services,
          and commercial add-ons require a paid purchase or license key.
        - If someone wants the paid layer, point them to your checkout links below.

        - Suggested Gumroad product name: `HelmGuard  — Cost & Policy Preflight - Operations Automation Toolkit Pro`
        - Monetization Readiness Score: `86/100`
        - Gumroad / Lemon Squeezy link: `https://kilbyverse.gumroad.com/l/okike`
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

        ### Suggested Cover / Thumbnail

        Create a polished Gumroad cover for 'HelmGuard CLI — Cost & Policy Preflight' showing a clean terminal-style panel, a bold title, a short value line ('Operations Automation Toolkit'), and 3 callouts for Pro features such as automation, analytics, and team workflows.

        ### Next Steps To Monetize This Tool

        1. Create a Gumroad product named 'HelmGuard  — Cost & Policy Preflight - Operations Automation Toolkit Pro'.
2. Upload the free MIT version as the lead magnet so users can try the useful core before paying.
3. Create the Pro offer using these starter tiers: Free MIT core | One-time Pro license: $49 | Optional maintenance or automation subscription: $12/month
4. Copy the suggested Pro features into your Gumroad offer and rewrite them as outcome-focused bullets.
5. Paste your real Gumroad link and Stripe link into README.md and MONETIZATION.md.
6. Share the MIT repo publicly only after the monetization links are live.

            ## Monitoring

            This project can write lightweight anonymous local usage events to `usage.log`.
            Set `TOOLFORGE_ENABLE_USAGE_LOGGING=false` to disable it completely.
            ToolForge Swarm can ingest those events to improve future versions.

            ## License

            MIT


## Get Pro Version
This MIT release is free to use and modify. If you want hosted workflows, team features, or premium automation, create a paid upgrade path and link it here.

- Suggested Gumroad product: `HelmGuard  — Cost & Policy Preflight - Kubernetes Teams Discover Cost Toolkit Pro`
- Suggested pricing: `Free MIT core | One-time Pro license: $49 | Optional maintenance or automation subscription: $12/month`
- Gumroad: `https://gumroad.com/l/your-product`
- Stripe checkout: `https://buy.stripe.com/your-link`
- Pro features: see `PRO_FEATURES.md`
