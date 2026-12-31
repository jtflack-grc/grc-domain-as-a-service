# Reference architecture: a domain-owned GRC control plane

**Status:** conceptual full-system architecture; the initial fixture-only [assurance-to-risk slice](benchmark-results.md) has been implemented and evaluated. Other interfaces and lifecycle below remain proposals, not deployed software. No live systems, scanning, credentials, employer or client data are required for the initial research prototype.

## Why not thirty applications?

The value chain of every exercise can be expressed with a small number of primitives: identify obligations and context; state an assertion; observe reality; execute a test; establish evidence quality/sufficiency; manage findings; choose a treatment; monitor change. The same enterprise object should not be independently re-entered into a risk workbook, PBC list, control catalog and customer questionnaire.

One modular monolith is the default, not fourteen microservices. Share a relational core plus an append-only artifact store. Separate module boundaries in code and schemas; version interfaces and add adapters only when they reduce duplication. Start local-first with deterministic fake inputs. Integrations remain read-only and explicitly authorized; no autonomous changes on live systems.

```mermaid
flowchart TD
    D["Source adapters: inventory, identity, configuration, tickets, documents"] --> N["NEXUS: normalized observations"]
    O["Frameworks, contracts, scope"] --> A["AXIOM: assertions and control definitions"]
    N --> S["SENTINEL: checks and decision receipts"]
    A --> S
    S --> W["WARRANT: evidence, sufficiency and review"]
    A --> W
    W --> F["Domain views and findings"]
    F --> R["INQUISITION + WARRANTED RISK: choices, risk and acceptance"]
    R --> P["Program profile, audit packet and executive roadmap"]
    F --> H["ATTEST: advisory drafts + human adjudication"]
    H --> W
    R --> C["Reassessment trigger"]
    C --> N
```

## Four shared services

| Service | Stable responsibilities | Minimum proof |
|---|---|---|
| AXIOM | Versioned assertions, owners, semantics, scope and mapping relationships | Control revision validation catches bad references and ambiguous test criteria |
| NEXUS | Canonical identity/resource graph, observed state, provenance and source coverage | Join independent fixtures and surface unmatched/unknown population |
| SENTINEL | Deterministic checks, schedules, policy gates, approved limited exceptions, receipts | Pass, failure, unknown and expired exception all observable and preserved |
| WARRANT | Artifact registry, request/claim associations, evidence adequacy and review | Same artifact used by two frameworks only where scope, period and objective match |

**Domain modules** use rather than replicate the four services. [Module registry](../data/modules.json) and [computed trace](computed-summary.md#module-traceability) map each back to source requirements.

| Domain | Responsibilities | Key data dependencies |
|---|---|---|
| CONFLUENCE | Framework versions, mappings, profiles, applicability | AXIOM + WARRANT |
| ENTITLEMENT | Identity resolution, owner and access/authority review | NEXUS + SENTINEL + WARRANT |
| DRIFT | Desired-state reconciliation against observed state | AXIOM + NEXUS + SENTINEL |
| EXPOSURE | Findings, remediation due dates, proof of closure | NEXUS + SENTINEL + WARRANT |
| COVENANT | Contractual obligations and flow-down, authority and review | AXIOM + WARRANT + risk decisions |
| ATTEST | Governed interpretation, AI advisory, cite and evaluate | AXIOM + WARRANT; optional model adapter |
| COUNTERPARTY | Supplier relationship, context and continuous reassessment | ATTEST + COVENANT + NEXUS + WARRANT |
| INQUISITION | Scoped risk scenarios, factor estimation, uncertainty, decision alternatives | Curated inputs from NEXUS + WARRANT, human validation |
| PROSPECTUS | Public disclosure observations, provenance and unknowns | WARRANT + INQUISITION |
| WARRANTED RISK | Treat/accept/avoid/transfer with authority and expiry | INQUISITION where justified, evidence and findings |

Executive assessments, PBC files, SSP/OSCAL exports, board memos and roadmaps are **views/adapters** rather than new systems of record. For legal/framework use, obtain applicable licensed texts and official versions; preserve references and original authored control statements. OSCAL is a useful exchange format, not proof of conformity or a reason to force all internal data into a single federal model.

## Canonical model and invariants

```mermaid
erDiagram
  CONTROL ||--o{ CONTROL_VERSION : versions
  OBLIGATION ||--o{ MAPPING : referenced
  CONTROL_VERSION ||--o{ MAPPING : mapped
  CONTROL_VERSION ||--o{ TEST_DEF : tested_by
  SUBJECT ||--o{ OBSERVATION : observed
  TEST_DEF ||--o{ TEST_RUN : executes
  SUBJECT ||--o{ TEST_RUN : scoped_to
  TEST_RUN ||--o{ CLAIM : yields
  CLAIM ||--o{ EVIDENCE_LINK : assessed_by
  ARTIFACT ||--o{ EVIDENCE_LINK : supports
  CLAIM ||--o{ REVIEW : adjudicated
  CLAIM ||--o{ FINDING : may_raise
  FINDING }o--o{ RISK_SCENARIO : informs
  RISK_SCENARIO ||--o{ RISK_ESTIMATE : quantified
  RISK_SCENARIO ||--o{ DECISION : governed
  DECISION ||--o{ ACTION : requires
  SUBJECT ||--o{ RELATIONSHIP : participates
```

Proposed fields and rules:

| Object | Essential fields / invariants |
|---|---|
| Subject and relationship | stable ID, type, valid_from/to, domain, ownership, relation kind, criticality; people/accounts/resources/vendors are not interchangeable |
| Obligation / mapping | source, version and effective date, exact criterion reference (not copied standards text), applicability rationale; mapped control version, scope, full/partial/not assessed, review |
| Control version / test | statement, accountable owner, bound context, design/operating distinction, predicate, expected evidence, test version, allowed state and cadence |
| Observation | source ID + original key, observed and collected times, source schema version, scope, entity, value, collection completeness, superseded state |
| Test run | immutable receipt ID, version, subject, time window, coverage manifest, result (pass/fail/unknown/error/not_applicable), reason, source observation references |
| Artifact | content digest, capture identity and timestamp, source context, period, classification, storage reference, retention, authenticity/integrity metadata |
| Claim / evidence link | assertion and precisely scoped subject/time, artifact references with relevance, integrity, completeness, freshness and sufficiency dimensions; adjudication independently records reviewer |
| Finding | stable deduplication key, source/claim, severity basis, first/last seen, treatment state, due date, owner, closure proof; missing result is not closure |
| Risk estimate | scenario definition, exposure boundary, time horizon, method and version, factor inputs with source/uncertainty, dependencies, assumptions, output range, limitations |
| Decision / action | proposal alternatives, cost, anticipated residual exposure, authority, owner, rationale, condition, validity window, approval and review trigger |
| Review / event | actor, role, action, entity revision, prior/new state, time, reason, linked evidence and immutable event identity |

Evidence is never globally trustworthy simply because it is hashed or signed. Integrity, authenticity, relevance, completeness, time applicability and sufficiency answer different questions. A valid signature can protect an incorrectly scoped observation. A missing data collector is not a passed test. Provenance must survive export and independent verification. A policy's statement is not proof of operation. A mapping edge cannot convert a partial control into assurance across frameworks.

## Four demonstration slices, not thirty apps

1. **Thin assurance spine — 10 + 13 + 09 + 14.** Versioned control, two deterministic fixture sources, join, test, evidence, review and traceable output. Include failed collection and stale evidence. Read-only synthetic data; local runtime.
2. **Identity and change — 03 + 19 + 25.** Use synthetic effective privilege and change records, approved exception UUID scoped to decision and state, review independence, expiration, invalidation and recheck. Reuse appropriate existing demonstrations.
3. **Supplier assurance — 08 + 17 + 26 + 27 + 29.** Fictional vendor report, coverage/caveat extraction, abstention, review and risk decision. One deliberate missing CUEC and one repeated but stale report. Human reviewer controls authority.
4. **Risk-first roadmap — 05 + 06 + 28 + 30.** Reproduce scenario assumptions, compare different treatment options and cost, output an executive decision with follow-up. Do not hide uncertainty or claim full FAIR from a simplified simulation. BIA/restore dependency extension is proposed because the original corpus did not provide one.

Each slice has a demo, but shared objects and schemas are the success criteria. Audit request views, policy text, SOC 2 and federal formats are additional adapters, not the schema core.

## Secure-by-design boundary

Start with fixture datasets and public references only. No scraping private trust centers, no scanning third-party infrastructure, no credentials in the repo, no auto-remediation on any real environment. Production is a different engineering problem: RBAC/SSO, tenant boundaries, least privilege, key management, encryption, retention and purge, data residency, secure updates/SBOM, backup/restore and RTO/RPO, monitoring, independent verification, approval delegation and incident responsibility. AI adapters must treat inputs as untrusted data, isolate read-only sources, default to advisory, log model and source versions, test for unsupported conclusions, give no unreviewed authority to publish or accept risk. Model availability and cost are dependencies too.

## Proposed next gate

The first high-value slice has been selected and implemented in `grc_slice/`, using public research patterns and independently authored code (not importing existing repositories). Its fixture evidence, risk decision and matched local evaluation are in [results](benchmark-results.md). The rest of this architecture remains prospective. The next gate is an authorized same-workload product trial using the [field protocol](../benchmark/field-protocol.md), not a general platform build. A full stack, cloud service and production compliance claims remain out of scope.
