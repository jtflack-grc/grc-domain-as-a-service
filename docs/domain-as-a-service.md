# Domain as a Service: an argument for domain ownership

**Working thesis, December 31, 2026.** The increasingly accessible means of implementing software change the build-versus-buy decision, but they do not automatically make an application trustworthy or a business a software vendor. The term *Domain as a Service* is a working label here, not a claim to have invented the phrase; DaaS is already overloaded in technology.

## What is actually scarce?

Generic software packages offer useful abstractions: an asset, a user, a compliance framework, a request, a finding. The difficulty is determining what an asset actually does, who can affect it, which financial or operational process depends on it, which evidence supports an assertion, and what the organization should do with an exception. Those meanings are local. A dashboard cannot learn them merely by installing an integration or coloring a control green.

In this proposed approach, **the domain is the stable layer**, with software chosen or generated to serve its semantics. Domain experts define assertions, boundaries, risk appetite, evidence sufficiency and decision rights. Replaceable implementation components ingest data, automate checks, present information and support workflows. Domain-owned does not mean every line must be written in-house; it means the organization can understand, govern, change and export its business logic and evidence without losing their meaning.

| Model | What is mostly purchased or maintained | Main benefit | Main exposure |
|---|---|---|---|
| Managed GRC SaaS | A shared hosted platform, connectors, updates and support | Time to usable workflow; amortized integrations and support | Pricing, portability, vendor-defined semantics and dependency |
| Source-available/self-hosted | Existing application operated by customer | Deployment/data control and potentially lower licensing outlay | Upgrade burden, operating skills, license restrictions |
| Domain-owned composable GRC | Own control/evidence/risk model; use appropriate services, packages and local adapters | Context fit, traceability, replaceability and experiments | Design/maintenance responsibility and integration failure |
| Fully custom platform | All application behaviors and operations | Maximum implementation flexibility | Highest prospective engineering and key-person exposure |

These are alternatives, not a maturity ladder. Managed SaaS may be the correct choice. A hybrid can own the semantics and buy the commodity operations.

## Why the thirty exercises are useful

The Club's deliberately small examples represent workflows rather than finished systems. The corpus shows strong repetition of the mechanics: controls and framework mappings, identity reconciliation, CI decisions, audit requests, evidence freshness, and remediation. Independent implementation of every workbook and Python demo would replicate the same data model repeatedly. The architectural proposition is to build a few testable primitives and attach domain-specific policy and decision workflows to them.

See [architecture](architecture.md) and the [assignment register](assignment-register.md). This is requirements evidence from a selected educational corpus, not a market-size estimate or proof that every GRC function is interchangeable. The underrepresentation of risk, business resilience and independent challenge is itself important: the platform must not inherit the sample's bias.

## A historical analogy: the AS/400

IBM introduced the AS/400 in 1988; integrated IBM i systems still illustrate a model of computing that puts data, operations and business applications close together. In the midrange world, a local team could understand its customer's work, design reports, adapt menus, extend application code and shape how the business operated. This is practitioner experience, not a claim that all organizations used the same architecture or that those systems were cheap to maintain.

The contemporary analogy is not a return to a particular operating system. It is the separation of knowledge about the business from vendor ownership of its implementation. AI assistance may reduce the cost of translating that knowledge into a working tool. It does not supply the acceptance tests, authority model, accountability, change discipline or continuity planning.

Sources: [IBM history of AS/400](https://www.ibm.com/history/as-400); [IBM i](https://www.ibm.com/products/ibm-i).

## The incumbent and the challenger

Vanta announced $400 million in annual recurring revenue on December 8, 2026 ([company announcement](https://community.vanta.com/x/announcements/msg_CpQEKcBa1hA3/vanta-has-reached-400m-in-arrthanks-to-you)); this is ARR, not profit or audited net income. TechCrunch reported a 16% workforce cut on December 15 ([report](https://techcrunch.com/2026/12/15/vanta-lays-off-%16-of-staff-ceo-says-company-got-more-sluggish-as-it-grew/)). Neither fact proves a causal link between AI, layoffs, subscription pricing or a declining market. Together they are an interesting juxtaposition about the economics of scale, worthy of investigation rather than a conclusion.

Crucially, the incumbent is adapting. Vanta describes its Trust Graph, APIs and agent capabilities with approval workflows and program context ([Vanta Agent](https://www.vanta.com/resources/the-vanta-agent-your-always-on-teammate); [earlier ARR and platform announcement](https://www.vanta.com/resources/vanta-crosses-300m-in-arr-as-growth-accelerates)). Drata markets automation, evidence management and audit workflows ([Drata compliance](https://drata.com/products/compliance)). Vendor descriptions demonstrate positioning, not measured accuracy or independent verification of features.

A directly relevant December release is [CISOKit](https://github.com/CISOKit/cisokit). Its README describes a self-hosted GRC workspace and its [license FAQ](https://github.com/CISOKit/cisokit/blob/main/LICENSE_FAQ.md) explains the source-available terms. [PolyForm Shield 1.0.0](https://github.com/polyformproject/polyform-licenses/blob/1.0.0/PolyForm-Shield-1.0.0.md) is competition-restricting; source availability is not equivalent to unrestricted open source. The public release is evidence of a feasible direction, not a measured deployment result. No claim is made that the author’s savings estimates are representative. CISO Assistant ([license](https://github.com/intuitem/ciso-assistant-community/blob/main/LICENSE.md)) and [Eramba Community](https://www.eramba.org/get-community) are other relevant alternatives. Their models differ; validate current licensing and feature availability before any reuse. No code from them is included here.

The competing idea already exists. That is a useful precedent, not a reason to clone the product. Differentiate through risk decision-making, legacy/hybrid evidence, and a transparent, repeatable comparative experiment.

## What AI does and does not prove

An agent can generate another version of a dashboard, but use of AI does not guarantee productivity. A [2025 METR randomized study](https://arxiv.org/abs/2507.09089) found experienced open-source developers took longer with the tools tested in that particular setting. Do not generalize that result to all 2026 tools, tasks or developers. [DORA's 2025 report](https://dora.dev/research/2025/dora-report/) likewise situates AI gains in the underlying organization and its practices. The relevant experiment is end-to-end functional and operational performance, not lines of code generated.

The specialist who knows which control actually limits loss, which contract applies, and which exception is defensible should retain decision authority. Evidence must be checked against the scope and claim, not merely cited. AI-generated outputs require independent validation and explicitly defined abstention. Model/provider choice is replaceable.

## The economic question

A license price is not the cost of operating compliance. Subscription fees must be compared against implementation, maintenance, connector change, secure hosting, review labor, support, exit, model costs and failure risk. The large platform may win because it shares maintenance across customers. The smaller domain-owned approach may win because it buys fewer unused features, handles locally valuable cases more accurately or avoids repeated translations of existing operational data.

Ownership is meaningful only if a second operator can understand, patch, restore, export and audit the system. A local project with one indispensable maintainer can be more fragile than SaaS. A tool with its entire business logic in nonportable prompts is likewise not domain-owned in the relevant sense.

The thesis is conditional: **when domain-specific fit and autonomy have demonstrable value exceeding incremental lifetime cost and risk, domain-owned software is a credible alternative.** See the proposed [benchmark](benchmark-design.md), including disconfirmation criteria.
