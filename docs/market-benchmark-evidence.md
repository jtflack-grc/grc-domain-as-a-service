# Comparative evidence: market benchmarks without false equivalence

**Research snapshot: December 31, 2026.** This is a source-led supplement to the [matched experiment](benchmark-results.md). Published customer stories, commissioned models, list prices and measured local execution are different classes of evidence. No commercial tenant was connected or independently benchmarked.

## Evidence ladder

| Tier | Observation | Supports | Does not establish |
|---|---|---|---|
| E1 | Replayed local fixture workload against prewritten labels | Specific test results and change drills on that workload | Production correctness, vendor superiority or operator savings |
| E2 | Same-edition, same-vendor published pricing/operating responsibility | Narrow hosting choice and fee differential | Feature parity at a particular deployed version, complete TCO or equivalent outcomes |
| E3 | Customer case studies with before/after denominators and workload definition | Plausible prior estimates and measurement design | Causality, representative savings, replication in our workload |
| E4 | Commissioned economic model/interviews | Explicit cost drivers and assumptions for sensitivity | Independently observed savings for every customer |
| E5 | Product documentation and capability description | What to investigate in an authorized trial | Product accuracy, speed or functional parity |

Labels classify the claim, not the overall trustworthiness of a publisher.

## 1. The best apples-to-apples market comparison found

[Eramba's official edition comparison](https://www.eramba.org/eramba-software) lists the **Enterprise** edition in both managed and self-hosted configurations:

| Same published product edition | Self-hosted | Vendor-hosted |
|---|---:|---:|
| Annual published fee | €2,500 | €5,000 |
| Users and data | Unlimited (per vendor) | Unlimited (per vendor) |
| Core use-case breadth | Seven | Seven |
| Hosting | Customer | Vendor |
| Updates | Customer-operated | Vendor-operated |
| Backups | Customer responsibility | Vendor responsibility |
| Support level | Standard | Priority |
| Release timing | After hosted releases | Earlier releases |

The common edition is the best available control against differences in feature packaging. It still has meaningful support/release differences. Community is not equivalent to Enterprise: their published scope excludes some capabilities such as automated account reviews. No deployment verified, no tax/contract or negotiated quote assumed; published terms can change. Use the edition table when comparing, not a free Community license against a full managed plan.

**Hosting premium = €2,500/year** on the observed list-fee basis. Over three years, the published fee difference is €7,500 before tax, setup, internal labor, hosting, support differences and risk.

For self-hosting versus the same hosted edition:

`Incremental annual self-host ops = infrastructure + (incremental operator hours × loaded rate) + other incremental cost`

Illustrative sensitivity, not measured labor or a quote: with €500/year infrastructure and a €100/hour loaded rate, self-hosting loses the list-fee advantage above **20 incremental operator hours per year** (assuming no other cost difference). That is only 1.67 hours per month. If the equivalent hosted/subscription tier still requires internal review, compare only *incremental* self-host operations. A support/service benefit or data-residency requirement could also change the decision. Do not mix this EUR evidence with USD risk model examples.

This anchors the maintenance question in an actual published same-product price distinction rather than conjectured $30–100k subscriptions. It is not a claim that Eramba satisfies our exact two-control workload.

## 2. Public customer evidence

Select sources with disclosed task, time unit and baseline where available, including favorable SaaS examples. Units are not pooled across organizations. Links checked on the research date.

| Source / type | Reported and derived comparison | Match to our experiment | Limits |
|---|---|---|---|
| [Hyperproof internal comparison: Azuqua vs Hyperproof](https://hyperproof.io/soc-2-cost-savings-quantified/) — vendor retrospective | Type I evidence gathering 60 → 20 hours (40 h saved); Type II gathering 100 → 32 hours (68 h saved). Combined evidence-only 160 → 52 h, 67.5% reduction, derived. | Track evidence gathering separately from validation, reviewer work and testing. | Two separate companies, one practitioner with different responsibilities; no matched population or complexity. Not independently audited. |
| [Bynder / Vanta](https://www.vanta.com/customers/bynder) — vendor customer story | Annual baseline of 500 h, estimated 375 h saved; implied 125 h remaining if scopes coincide, 75% reduction. | Annual maintenance/review workload and workflow automation. | Broad security program, not claim-level evidence adjudication; customer estimate. |
| [Unblocked / Drata](https://drata.com/customers/unblocked) — vendor customer story | Roughly 30–40 audit evidence requests and about 0.5 hours to prepare evidence for one manual monitor; some evidence-ready audits lasted 1–2 weeks. | Human minutes per evidence item is a valuable future measurement. | Requests and manual monitors are not necessarily the same population; do not multiply them into alleged savings. Audit elapsed duration is not labor time. |
| [Modern Health / Vanta](https://www.vanta.com/customers/modern-health) — vendor customer story | More than 100 h/year saved on security and compliance tasks; audit collection shortened to under one week from a period described in months. | Recurring automation and evidence collection cycle. | Baseline hours, precise duration and control count absent; no exact percentage. |
| [Ashby / Vanta](https://www.vanta.com/customers/ashby) — vendor customer story | Estimated 4–8 h/week saved on evidence and monitoring. | Recurring labor clock. | No baseline or working-week count; don't assume annual realized savings. |
| [Fern / Vanta](https://www.vanta.com/customers/fern) — vendor customer story | Reports 5 h/week and 200 h/year. | Explicit annualization check. | Implied 40 applicable weeks/year, not 52. Do not silently annualize heterogeneous weekly claims. |
| [Lemonade / Drata](https://drata.com/customers/lemonade) — vendor customer story | Prior 500–600 h estimated across the team; later 35–40 h evidence gathering reported by the CISO. | Avoid mixing team and individual labor. | Different personnel, scope and denominators, so no derived percentage from those figures. |
| [Brex / Drata](https://drata.com/customers/brex) — vendor customer story | Monitoring integrated identity, code, HR and cloud systems; reported 81% continuous-test pass rate during rollout. | Same broad source classes as the architecture; control-result distribution. | Control pass rate is not evaluator accuracy or false-pass rate. No matched workload. |
| [Acuity International / Hyperproof](https://hyperproof.io/case-studies/acuity-international-reduced-grc-workload/) — vendor customer story | SSP preparation 30 → 3 h, 90% reduction calculated; audit preparation reported to improve from a roughly 300 h baseline. | Control catalog reuse and risk/finding linkage for later federal adapters. | SSP generation differs from validating source evidence; no independent time study. |

### Arithmetic check, not a judgment on the vendor

Hyperproof's internally published comparison contains a useful inconsistency to preserve: its headline claims 205 hours saved (69%), but its displayed totals are 297 versus 112 hours, arithmetically 185 hours (62.3%). The component evidence collection figures are internally reconcilable (160 to 52 hours). We use the latter in the ledger and identify the discrepancy rather than relying on the headline. There may be omitted activities or a transcription issue; the underlying time sheets were not available.

## 3. A disclosed economic model (white paper)

[Forrester TEI study for Optro](https://tei.forrester.com/go/optro/grcsoftwareplatform/?lang=en-us) ([executive summary](https://tei.forrester.com/go/optro/executivesummary/?lang=en-us); [commissioning disclosure](https://optro.ai/resources/ebook/the-total-economic-impact-of-optro)) is a 2026 commissioned economic study based on interviews and a modeled composite. It supplies a more explicit control-level denominator than most customer stories. It is not a randomized comparison.

Reproduce the **composite assumptions**, not the advertised ROI:

| Input | Published model assumption |
|---|---:|
| Annual control tasks | 900 |
| Before per task | 16 h |
| Unique portion | 60% at 8 h after |
| Overlapping portion | 40% at 1 h after |
| Derived baseline labor | 14,400 h/year |
| Derived after labor | 4,680 h/year |
| Derived labor saved | 9,720 h/year (67.5%) |
| Equivalent weighted hours per task | 16 → 5.2 |

Calculation: 900 × 16 - (900 × .6 × 8 + 900 × .4 × 1) = 9,720. The composite additionally recaptures only part of productivity, risk-adjusts benefits and discounts future cash flows. Do not treat modeled hours as directly observed or convert them into an actual headcount reduction. Nor compare 16 human hours per control task, including setup/testing/documentation, against our machine runtime.

This model suggests a **reusable measurement unit**: minutes of operator work per unique control claim versus incremental reused claim. Both must meet equivalent scope, period and evidence sufficiency. For a genuine matched workload, hold the overlap mix fixed and account for review and maintenance.

## 4. Product capability evidence, not scoring

- [Vanta custom tests](https://help.vanta.com/en/articles/11345522-creating-custom-tests) and [API overview](https://help.vanta.com/en/articles/11345411-vanta-api) describe custom data integration and tests. Test availability is plan-dependent; [developer documentation](https://vanta.mintlify.app/docs/concepts/tests) notes limits on resource properties and authoring. [Export documentation](https://help.vanta.com/en/articles/14998654-exporting-your-data-from-vanta) describes data exports; verify claim-level provenance and loss-model portability in a trial. No score yet.
- [CISO Assistant self-hosted](https://intuitem.com/self-hosted-grc), [capabilities](https://intuitem.com/ciso-assistant), [edition docs](https://github.com/intuitem/ciso-assistant-community/blob/main/product-docs/introduction/editions.md) and [license](https://github.com/intuitem/ciso-assistant-community/blob/main/LICENSE.md) document community and commercial paths, risk and evidence functions, and responsibility for infrastructure, backups and changes. Docker not available in this experiment; no exact feature or performance score.
- [Eramba's same-edition matrix](https://www.eramba.org/eramba-software) gives a stronger controlled hosting comparison. Both deployments must still execute the actual fixture suite.
- [NIST assessment case methodology](https://csrc.nist.gov/projects/risk-management/about-rmf/assess-step/assessment-cases-overview) distinguishes depth and coverage and assessment methods; reason enough to measure evidence adequacy separately from execution. Our two fixture checks are not formal assessments against NIST.

## 5. What we can compare today versus later

| Comparison | Comparable now? | Why |
|---|---|---|
| Python vs SQL rule outcomes, identical fixtures | Yes | Same claim predicates and gate/model, author-defined ground truth |
| Python vs SQL machine replay time | Narrowly | Same local runner; no operator labor |
| Eramba Enterprise hosting fee differential | Yes, limited to published list fees | Same edition; operational responsibilities differ |
| Hyperproof reported evidence-gathering before/after | With caveats | Same activity label, different organizations |
| Optro modeled control-task time before/after | Model only | Composite assumptions disclosed, not direct measurement |
| Domain-owned vs deployed SaaS / packaged self-hosted product | Not yet | Authorized matched trial measurements absent |
| True ongoing maintenance and three-year TCO | Not yet | Simulated change drills and fee evidence are not time-series operations |

The public figures establish that incumbents have real claims of value and that self-hosting is not automatically cheaper. They supply hypotheses and denominators, not our conclusion.

Next use the [field protocol](../benchmark/field-protocol.md) to gather actual cross-platform and reviewer-level observations. The experiment must remain capable of finding that a bought solution is better.

### Published terms clarification

The €7,500 three-year difference above repeats annual undiscounted list fees; it is **not** a matched three-year contract quote. The [vendor order page](https://www.eramba.org/order) also publishes a discounted multi-year hosted option (verify actual plan, dates and self-hosted term before calculating a paired price difference). Do not assume the on-premises discount schedule matches hosted. Record the same term, support rights, tax/currency treatment and renewal assumptions when available; any paid training belongs in upfront cost if actually incurred. Community cloud availability is advertised separately as forthcoming; an available hosted Community deployment has not been verified. The no-cost trial tests a narrower Community workload, not Enterprise parity.
