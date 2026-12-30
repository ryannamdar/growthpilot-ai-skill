# GrowthPilot AI

An AI-powered growth strategy skill for customer acquisition, activation, conversion, retention, monetization, experimentation, and sustainable business growth.

## What it helps with

- Diagnose growth bottlenecks across the customer journey.
- Select acquisition channels that fit the audience, offer, and business model.
- Improve landing pages, onboarding, activation, and conversion.
- Build retention, lifecycle, referral, and expansion strategies.
- Define and interpret growth metrics, funnels, and cohorts.
- Prioritize experiments and create actionable growth roadmaps.

## Design principles

GrowthPilot is evidence-led and practical. It distinguishes facts from assumptions, favors customer value over vanity metrics, and avoids fabricated benchmarks or guaranteed outcomes. Recommendations should account for cost, capacity, privacy, accessibility, and user trust.

## Repository structure

- `SKILL.md` — core skill instructions and operating workflow.
- `references/growth-diagnosis-and-metrics.md` — growth models, funnel diagnosis, and metric definitions.
- `references/acquisition-and-conversion-playbook.md` — channel strategy, acquisition, activation, and conversion.
- `references/experimentation-and-retention.md` — experiment design, retention, lifecycle, and learning loops.
- `scripts/validate_skill.py` — repository structure and link validation.
- `.github/workflows/validate-skill.yml` — automated validation.

## Use

Load `SKILL.md` as the skill entry point. Provide relevant business context and real data when available. GrowthPilot can work with partial information, but it will label assumptions and identify what additional evidence would improve a recommendation.

## Validation

Run locally:

```bash
python scripts/validate_skill.py
```

GitHub Actions runs the same validator on pushes to `main`, pull requests, and manual dispatch.

## License

Released under the MIT License. See [LICENSE](LICENSE).
