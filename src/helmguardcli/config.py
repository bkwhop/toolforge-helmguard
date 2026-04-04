from __future__ import annotations

TOOL_NAME = "HelmGuard CLI — Cost & Policy Preflight"
TOOL_TAGLINE = "Preflight cost and policy checks for Helm deployments"
ANALYSIS_DIMENSIONS = [
    "Cost analysis using OpenCost models",
    "Policy compliance with Kyverno/Rego",
    "Resource allocation limits and replicas",
    "Deployability scoring and budget impact",
]
INTAKE_FIELDS = [
    {"name": "field_1", "label": "What are the resource limits set in your values.yaml?"},
    {"name": "field_2", "label": "Have you defined replicas for all services?"},
    {
        "name": "field_3",
        "label": "Are there any known policies that your deployment must comply with?",
    },
    {"name": "field_4", "label": "What cloud environment pricing data are you using?"},
]
RECOMMENDATION_RULES = [
    "Flag configurations without defined resource limits",
    "Use OpenCost models to suggest cost-effective resource settings",
    "Highlight policy violations using Kyverno/Rego rules",
    "Provide a deployability score based on cost and policy compliance",
]
REPORT_SECTIONS = [
    "Introduction to preflight checks",
    "Summary of analyzed Helm values",
    "Cost estimation and budget impact analysis",
    "Policy compliance results",
    "Recommendations and next steps",
]
