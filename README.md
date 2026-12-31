# GRC Domain as a Service

**Thirty portfolio assignments. One research corpus. A hypothesis about who should own GRC software.**

A public research and architecture project by John Flack, FAIR-CCRP, exploring the December 2026 GRC Engineering Club *Get Hired Month* series as a requirements-discovery exercise. It is not a job application, a competing commercial GRC product, a completed GRC platform, or an official Club project.

## Findings

- 30 assignments reference 35 distinct advertised role leads, including one community-only lead.
- 20 assignments chiefly concern control design, technical assurance, or audit evidence; three chiefly concern risk analysis. One explicitly calls for FAIR.
- The underlying tasks repeat: define controls, ingest observations, test, collect and review evidence, manage exceptions, and make decisions.
- Four shared services and ten domain modules can represent the entire corpus without creating thirty disconnected applications.
- An independent, domain-owned approach deserves a fair comparison with managed SaaS and existing self-hosted alternatives. Lower development friction does not eliminate maintenance, security, governance or operational cost.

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
| [Benchmark design](docs/benchmark-design.md) | An experiment that could disprove the thesis |
| [Editorial brief](docs/editorial-brief.md) | Long-form opinion-piece argument, evidence and open questions |
| [Research companions](docs/research-companions.md) | Additional leads, webinars, and the SaaS debate |

The canonical corpus is [projects.json](data/projects.json); [CSV](data/projects.csv) is available for analysis and [summary.json](data/summary.json) for downstream reporting. [Module definitions](data/modules.json) are analyst-defined and nonexclusive.

## Reproduce

Python 3, standard library only. From the repository root:

```sh
python scripts/analyze.py
python scripts/analyze.py --check
python -m unittest discover -s tests -v
```

The script validates the corpus and regenerates the summary, CSV, and register. It does not contact external systems. No credentials, scans, paid services, workplace data, or live infrastructure are required. This snapshot records a research design as of December 31, 2026; no product functionality or benchmark findings are implied.

## Attribution and permissions

The assignment prompts were inspired by AJ Yawn and GRC Engineering Club's December 2026 Get Hired Month series. The catalog paraphrases those prompts, separately documents role-source leads, and adds independent analysis. This project is not endorsed by any cited employer, vendor or community. Primary job listings may expire; source status is not a claim that a vacancy remains open. No paid content, email access tokens, proprietary standard text, or third-party source code is redistributed. Public visibility does not itself confer an open-source license; a prospective implementation license is a separate decision.
