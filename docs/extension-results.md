# Extended assurance research lab

This extension strengthens the earlier fixture experiment rather than claiming a complete assurance product. The [interactive explorer](explorer/index.html) is a static, local-first presentation of generated research results. No real system access, subscriptions, credentials, or proprietary framework content is required.

## Results and boundaries

| Experiment | Demonstrated | Not demonstrated |
|---|---|---|
| Original matched fixture | Python and SQL reference each matched 40/40 control states, 20/20 scenario recommendations and 5/5 accelerated change drills | Blind independent evaluation; production assurance, operational history or supplier equivalence |
| Versioned obligation contracts | 20 cases × 10 original proxy claims; baseline four eligible claims link to two receipts. Source edition, applicability, objective, directional mapping, implementation and procedure have separate identities. | Official framework coverage, certified mappings, actual reviewer approvals |
| Review lifecycle | Fictional open → temporary exception → reopened following expiry → closure after later independently reviewed same-control retest; original failure and risk recommendation preserved | Real signer identity, authenticated authorization, actual risk acceptance or closure |
| Request consolidation | Ten synthetic requests become seven collection asks; audience change yields eight and changed unreviewed contract yields ten | Actual reviewer time, actual evidence reuse or labor savings |
| Population test | 24/24 runs at 50, 500, 5,000 and 25,000 subjects per control population; Python and SQLite, clean/mixed/missing cases; authored oracle checks identities, counts and classification | Production load/concurrency, ingestion performance, service uptime or independent ground truth |
| IBM i specialization | Eight of eight synthetic authority cases match labels; known failure and separate unresolved path both preserved | Native IBM i authority resolution, collection, actual host tests or calibrated financial losses |
| NovaTrust | Pinned source subset executed: baseline 6 PASS, 3 FAIL, 1 UNKNOWN; retest 7 PASS, 2 FAIL, 1 UNKNOWN. Two shared enabled-subject cases and two diagnostics agree. | Full platform deployment, equivalent broader workload, comparative quality, TCO or efficiency |
| Eramba Community / Enterprise / managed SaaS | Protocol, published economic context and original profile import drafts | Actual tenant execution, actual integration costs, day-30/90 operations |

All comparisons use synthetic fixtures and author-defined expected outcomes. A hash can catch altered bytes and inconsistent derivations; it cannot authenticate a collector or establish real-world completeness. An exact mapping in the lab is an authored assertion, not any assurance body's determination. A partial or merely supporting mapping remains unassessed; an unmapped requirement is not automatically inapplicable. A revision of source/objective requires re-adjudication. Reuse allows a single receipt to support distinct reviewed claims only when scope, time, implementation and procedure match; it does not transform outcomes into passes.

## What we learned from NovaTrust

Richard Dor's [NovaTrust](https://github.com/richard-dor/novatrust), at [pinned revision](https://github.com/richard-dor/novatrust/tree/53e823188f0a1a065bc5873d12ac50678776d9c0), is a useful independent interpretation of the same Get Hired Month requirements. Its fictional enterprise, capability catalog, common-control design and explorer illustrate coherent program architecture. We adopted the general design ideas of explicit obligation contracts and a navigable presentation, with independently written implementation, original fixture content and a different decision-centered explorer. The peer project's original source is MIT-licensed at the pinned revision; no third-party source code, fictional enterprise content or interface has been incorporated into this repo.

For the narrow executable check, six source/license/data files were separately retrieved and pinned by SHA-256 plus Git blob ID in [source manifest](../benchmark/novatrust/source-manifest.json). The optional adapter verifies hashes and uses a temporary isolated Python invocation, not credentials or infrastructure. The run used Python 3.12.16 and jsonschema 4.26.0. Retrieve the exact revision in a separate directory and review it before execution. Do not assume that other revisions or paths are compatible.

- N01: enabled privileged account with active owner — PASS in both.
- N02: enabled privileged account with departed owner — FAIL in both.
- N03: required evidence absent — UNKNOWN in both.
- N04: evidence stale under both rules — UNKNOWN in both. This is not evidence of identical freshness thresholds.
- N05: disabled departed account — NovaTrust PASS, domain-owned UNKNOWN (no eligible subject for this claim). Excluded from scoring because the population/claim semantics differ.

The first two are a tiny common assertion cohort; N03–N04 are diagnostics. The other result exposes a contract design difference rather than a defect or a winner. See [raw reference results](../reports/novatrust-reference.json). This is an independently run slice of source, not an enterprise platform comparison.

## Run the extensions

From the repository root, with Python 3.12 (standard library):

```sh
python -m unittest discover -s tests -v
python scripts/analyze.py --check
python -m grc_slice benchmark
python -m grc_slice.frameworks
python -m grc_slice.contracts
python -m grc_slice.review
python -m grc_slice.reuse
python -m grc_slice.scale
python -m grc_slice.ibmi
python scripts/build_explorer.py
python scripts/build_explorer.py --check
```

Open `docs/explorer/index.html` locally. No server or external network is needed. To serve via GitHub Pages, use Settings → Pages → Deploy from a branch → main /docs. This is separate from the test workflow.

The optional peer reproduction requires the verified source snapshot and jsonschema 4.26.0 installed in a separate environment:

```sh
python -m grc_slice.nova_reference /path/to/pinned/novatrust
```

The checked-in [scale timing snapshot](../reports/scale-runtime.json) records one instrumented local run per configuration, not repeatable timing guarantees. The recorded elapsed times and traced Python peaks are available in the snapshot; measurements depend on the code revision and runner. Times cover evaluation only, not fixture generation, external ingestion, I/O or people; traced allocations exclude SQLite native memory. To repeat locally, run `python -m grc_slice.scale --measure` and rebuild the explorer. This timing report is intentionally not regenerated in deterministic CI.

## Authoritative artifacts

- [Contract registry](../fixtures/assurance_contracts.json) and [claim evaluation](../reports/contract-evaluation.json)
- [Simulated review records](../reports/human-review.json)
- [Collection consolidation](../reports/request-reuse.json)
- [Population correctness report](../reports/scale-results.json)
- [IBM i case inputs and receipts](../reports/ibmi-assurance.json)
- [Field protocol](../benchmark/field-protocol.md) and [original results](benchmark-results.md)

Next meaningful evidence: independently adjudicate the common workloads; execute an isolated Eramba Community test using its available edition capabilities; record setup, review, exception, export, upgrade and restoration time. Repeat on day 30/90. A documented or public vendor claim is not a measured outcome. If competing platforms cover the same obligations at lower complete cost or higher verified assurance quality, the domain-owned approach loses for that workload.
