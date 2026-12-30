# Growth Diagnosis and Metrics

## Start with the business model

Clarify:
- Who is the customer, user, buyer, and decision-maker?
- What job or problem does the product solve?
- What is the value proposition and core activation event?
- How does the business earn revenue (subscription, transaction, usage, services, advertising, or another model)?
- What stage is the business at, and what constraints shape growth?

Do not assume a single funnel fits every business. A self-serve SaaS product, marketplace, ecommerce store, and enterprise sales motion need different journey maps and definitions.

## Diagnose the customer journey

Map relevant stages, for example:
1. Awareness and discovery
2. Visit or lead
3. Signup, inquiry, or first purchase
4. Activation and first value
5. Repeat use or purchase
6. Retention and renewal
7. Referral, advocacy, or expansion

For each stage, record the denominator, numerator, conversion rate, segment, time window, and data source. Identify the largest meaningful drop-off, but investigate volume, value, and customer mix before declaring it the main bottleneck.

## Metric definitions

Agree on definitions before comparing results.

- **Conversion rate:** desired completed actions divided by eligible opportunities, for a defined cohort and period.
- **CAC:** attributable acquisition and sales costs divided by new customers acquired in the same defined period. State included costs and attribution approach.
- **LTV:** expected customer value over a stated horizon. Clarify whether it means revenue or contribution margin and how churn/retention is modeled.
- **LTV:CAC:** LTV divided by CAC, meaningful only when definitions, cohorts, and time horizons are compatible.
- **Payback period:** time required for cumulative contribution from a customer to recover acquisition cost.
- **Churn:** customers or recurring revenue lost over a period divided by the relevant starting base; specify logo versus revenue churn.
- **Retention:** share of a starting cohort that returns or remains active at a defined interval using a clear activity definition.
- **Activation:** completion of the behavior that indicates a user has experienced initial product value.

## Analysis practices

- Segment by acquisition source, customer type, geography, plan, device, and cohort only where data supports it and privacy permits.
- Use cohort analysis to avoid misleading aggregate averages.
- Separate leading indicators (such as activation) from lagging outcomes (such as revenue).
- Track guardrails such as refunds, complaints, unsubscribe rates, support burden, gross margin, and customer satisfaction.
- Check instrumentation, missing data, duplicate events, attribution gaps, seasonality, and changes in definitions.
- Do not compare metrics across periods without checking campaign mix, pricing, product changes, and cohort maturity.

## Useful formulas

`Conversion rate = conversions / eligible opportunities × 100%`

`CAC = acquisition and sales costs / new customers acquired`

`Payback months = CAC / monthly contribution margin per customer`

These are simplified formulas. State exclusions and assumptions, and avoid using them when the inputs are not comparable.

## Diagnosis output

A useful diagnosis contains:
- Objective and baseline
- Metric definitions and data source
- Funnel or cohort evidence
- Most plausible bottleneck(s)
- Alternative explanations and confidence
- Recommended next measurement or experiment
