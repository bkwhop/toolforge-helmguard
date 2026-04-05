# Pro Features

            The MIT core should remain genuinely valuable. Use this file to document the revenue path for paid upgrades.

            ## Monetization Readiness Score

            86/100 - Strong monetization setup. Add real checkout links and launch assets to publish confidently.

            ## Pro Licensing Rules

            - The free core in this repository is MIT-licensed.
            - Pro features are commercial and should be enabled only when the buyer has a valid license key or paid subscription.
            - Premium templates, policy packs, hosted workflows, advanced exports, and managed automation should stay on the paid side.

            ## Suggested Pro Scope

            - Batch processing and multi-project scans
- Advanced exports and branded reports
- Automation hooks for CI, cron, or team workflows
- Policy packs, custom rules, or premium templates

            ## Gumroad Setup Checklist
            - Gumroad product link: `https://kilbyverse.gumroad.com/l/okike`

            - Create a Gumroad product draft named 'HelmGuard  — Cost & Policy Preflight - Operations Automation Toolkit Pro'.
- Paste the ready-to-copy product description and keep the first sentence as your simple sales hook.
- Upload the MIT version as the free lead magnet so people can try the core workflow before buying.
- Create your Pro tier using the suggested pricing and Pro features below.
- Upload a simple cover image using the suggested cover description.
- Paste your real Gumroad and Stripe links back into README.md and MONETIZATION.md.
- Mirror the same offer in Stripe if you want a second checkout path.

            ## Next Steps To Monetize This Tool

            1. Create a Gumroad product named 'HelmGuard  — Cost & Policy Preflight - Operations Automation Toolkit Pro'.
2. Upload the free MIT version as the lead magnet so users can try the useful core before paying.
3. Create the Pro offer using these starter tiers: Free MIT core | One-time Pro license: $49 | Optional maintenance or automation subscription: $12/month
4. Copy the suggested Pro features into your Gumroad offer and rewrite them as outcome-focused bullets.
5. Paste your real Gumroad link and Stripe link into README.md and MONETIZATION.md.
6. Share the MIT repo publicly only after the monetization links are live.

            ## Monetization Readiness Checklist

            - [ ] Gumroad product created for 'HelmGuard  — Cost & Policy Preflight - Operations Automation Toolkit Pro'
- [ ] MIT version uploaded as the free lead magnet
- [ ] Pro tier created with clear pricing and value positioning
- [ ] Real Gumroad link pasted into README.md
- [ ] Real Gumroad and Stripe links pasted into MONETIZATION.md
- [ ] PRO_FEATURES.md reviewed so the paid offer matches the real upgrade path

            ## License Key Validation Example

            Example license-key check:

```python
import os

license_key = os.getenv("TOOLFORGE_PRO_LICENSE_KEY", "").strip()
pro_enabled = license_key.startswith("tfpro-") and len(license_key) >= 16
```

            ## Activation Into Paid Value

            - Show the free workflow first and let the user succeed quickly.
            - Offer Pro when the user wants speed, exports, automation, history, or collaboration.
            - Keep upgrade messaging helpful, never spammy.
- Batch processing across multiple projects
- Advanced exports, branded reports, and policy packs
- CI automation, scheduled scans, and webhook workflows
- Priority support and premium templates
