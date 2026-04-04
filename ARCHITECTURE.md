# Architecture

            ## Summary

            HelmGuard CLI is a cost and policy preflight check tool for Kubernetes Helm deployments, aimed at preventing cost overruns and policy violations by analyzing Helm values before deployment.

            ## Mermaid

            ```mermaid
            graph TD; A[User] -->|Installs| B[HelmGuard CLI]; B -->|Inputs| C[Helm chart values]; C --> D[Cost & Policy Analysis]; D --> E[Deployability Score & Report];
            ```

            ## Decisions

            - Use MIT-licensed open-source core
- Integrate with OpenCost models for cost estimation
- Support Kyverno/Rego policy packs for governance
- Design CLI for easy integration into CI/CD pipelines
