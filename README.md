# GRC Domain as a Service

**Thirty portfolio assignments. One research corpus. A hypothesis about who should own GRC software.**

A public research and architecture project by John Flack, FAIR-CCRP, exploring the December 2026 GRC Engineering Club *Get Hired Month* series as a requirements-discovery exercise. It is not a job application, a competing commercial GRC product, a completed GRC platform, or an official Club project.

## Findings

- 30 assignments reference 35 distinct advertised role leads, including one community-only lead.
- 20 assignments chiefly concern control design, technical assurance, or audit evidence; three chiefly concern risk analysis. One explicitly calls for FAIR.
- The underlying tasks repeat: define controls, ingest observations, test, collect and review evidence, manage exceptions, and make decisions.
- Four shared services and ten domain modules can represent the entire corpus without creating thirty disconnected applications.
- An independent, domain-owned approach deserves a fair comparison with managed SaaS and existing self-hosted alternatives. Lower development friction does not eliminate maintenance, security, governance or operational cost.

## Explore the lab

**[Interactive assurance explorer](https://jtflack-grc.github.io/grc-domain-as-a-service/explorer/)** · [Extended results and replication](docs/extension-results.md) · [Assurance and research pass](docs/assurance-research-pass.md)

The extension adds versioned obligation contracts, simulated human adjudication with expiry and retest, conservative request consolidation, a 25,000-subject population experiment, and an IBM i effective-authority fixture. A further assurance pass adds 15 defensive regression challenges, analytical cross-checks for four risk states, interactive decision sensitivity and a stricter field-trial quality gate. Third-party product field trials remain unrun. The explorer is available through GitHub Pages and can also be opened locally from `docs/explorer/index.html`.

## Executable research slice

**Steps 2–3 implemented and tested; step 4 partially executed.** A fixture-only assurance-to-risk workflow connects two versioned controls to source coverage, claim-specific evidence, test receipts, findings, a bounded loss scenario and a human-review treatment recommendation. Twenty synthetic cases, 40 control outcomes, 20 scenario decisions and five accelerated maintenance drills are reproducible. Both Python and a local SQL predicate reference matched the author-defined fixture oracle; no external GRC tenant has been tested. The population experiments and supporting research methods are documented in the extension.

| Artifact | Purpose |
|---|---|
| [Experiment results](docs/benchmark-results.md) | End-to-end results, risk scenario, portability and comparison boundaries |
| [Market benchmark evidence](docs/market-benchmark-evidence.md) | Paired published hosting fees, customer studies and commissioned economic models |
| [Assurance and research pass](docs/assurance-research-pass.md) | Verified receipt replay, risk arithmetic and sensitivity, field-trial readiness and framework boundaries |
| [Field trial protocol](benchmark/field-protocol.md) | Equivalent inputs, quality gates, effort and lifetime-cost measurement |
| [Free Eramba and framework trial](docs/eramba-free-framework-comparison.md) | Zero-cost comparator, content licensing, ten original cross-profile claims and import drafts |
| [Sample proof packet](reports/sample-proof.json) | Portable degraded → later synthetic retest, receipts and proposed closure |
| [Matched benchmark JSON](reports/matched-benchmark.json) | Full local results and explicit NOT_RUN external comparators |

```sh
python -m grc_slice demo
python -m grc_slice verify reports/demo-bundle.json
python -m grc_slice benchmark
python -m grc_slice.frameworks
python -m unittest discover -s tests -v
```

No credentials, subscriptions, containers, connection to external systems or paid dependencies are required to replay this local experiment. The [catalog](fixtures/catalog.json), [model](fixtures/risk_model.json), [raw workload](fixtures/workload.json) and [expected results](fixtures/expected.json) are checked in. All inputs and risk estimates are fictional; no automated risk acceptance or production assurance claim.

## Read the research

| Artifact | Purpose |
|---|---|
| [Assignment register](docs/assignment-register.md) | GHM-01–30: original requirements paraphrased, role leads, LOE, critique, dispositions and upgrade paths |
| [Methodology](docs/methodology.md) | Coding, source checks, limitations, and replication |
| [Market analysis](docs/market-analysis.md) | What the selected vacancies and exercises actually signal |
| [Computed summary](docs/computed-summary.md) | Reproducible counts and module traceability |
| [Reference architecture](docs/architecture.md) | Shared services, domain modules, lifecycle and proposed vertical slices |
| [Portfolio reuse](docs/portfolio-reuse.md) | Existing public work that may be reused or adapted |
| [Domain as a Service](docs/domain-as-a-service.md) | Thesis, alternatives, historical analogy and counterarguments |
| [Benchmark design](docs/benchmark-design.md) | Pre-study design and falsification criteria |
| [Research companions](docs/research-companions.md) | Additional research leads and webinars |

The canonical corpus is [projects.json](data/projects.json); [CSV](data/projects.csv) is available for analysis and [summary.json](data/summary.json) for downstream reporting. [Module definitions](data/modules.json) are analyst-defined and nonexclusive.

## Reproduce

Python 3, standard library only. From the repository root:

```sh
python scripts/analyze.py
python scripts/analyze.py --check
python -m unittest discover -s tests -v
```

The script validates the corpus and regenerates the summary, CSV, and register. It does not contact external systems. No credentials, scans, paid services, workplace data, or live infrastructure are required. The corpus snapshot records the original research design as of December 31, 2026. The separate fixture experiment documents measured local results, not production functionality or vendor comparison results.

## Attribution and permissions

The assignment prompts were inspired by AJ Yawn and GRC Engineering Club's December 2026 Get Hired Month series. The catalog paraphrases those prompts, separately documents role-source leads, and adds independent analysis. This project is not endorsed by any cited employer, vendor or community. Primary job listings may expire; source status is not a claim that a vacancy remains open. No paid content, email access tokens, proprietary standard text, or third-party source code is redistributed. Public visibility does not itself confer an open-source license; a prospective implementation license is a separate decision.
