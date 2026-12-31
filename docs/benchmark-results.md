# Matched comparative experiment — phase one results

**Result snapshot:** December 31, 2026. Executed on synthetic inputs only, no vendor accounts, no changes to live infrastructure. The repository previously described a research proposal; this commit provides an executable vertical slice and first measurements. It does not claim a completed GRC platform.

## 1. Assurance → decision

AXIOM defines two versioned controls. NEXUS reads source contracts and normalizes HR, IAM, change and exception records (including the HR producer v2 adapter). WARRANT checks digests, dates, assessment scope, declared completeness, coverage count, schemas and identity ambiguity. SENTINEL executes the deterministic rules and records claim-specific evidence, statuses and receipts. A narrow scenario model translates evidence-backed outcomes into an explicit analyst-assumed susceptibility state, runs an annual loss simulation, and proposes treatment for human review.

- AC-001: enabled privileged **human** accounts reconcile to uniquely active HR identities. Service accounts are intentionally excluded and need a separate control.
- CM-001: observed executed changes need an independent prior approval or a scoped independent exception valid at execution. The fixture tests prior approval, not the approver's actual delegated financial authority.
- PASS and FAIL only follow adequate declared fixture inputs. Missing/stale/wrong-scope/invalid/ambiguous information returns UNKNOWN. A valid exception remains EXCEPTION, not PASS. Complete empty populations produce no affirmative operating conclusion.
- The evidence seal is a deterministic content digest, not a trusted timestamp or signature. The source's population count and authenticity are declared fixture assumptions. Human review and real source completeness are not demonstrated.
- Findings remain open for review; the January retest proposes closure only, retaining both receipts. No authorization to accept risk, close findings or change a real system is performed.

Run from repository root (Python standard library):

```sh
python -m grc_slice demo
python -m grc_slice verify reports/demo-bundle.json
python -m grc_slice benchmark
python -m unittest discover -s tests -v
python scripts/analyze.py --check
```

Published [sample proof](../reports/sample-proof.json) contains F04 and F05 inputs, catalog, model, actual receipts, risk decisions, finding and proposed closure transitions, plus a replayable digest. The complete generated bundle is local output. [Benchmark JSON](../reports/matched-benchmark.json) holds all per-case results and accelerated maintenance results. [Fixture workload](../fixtures/workload.json) is the raw source, [expected labels](../fixtures/expected.json) the separate author-defined oracle.

## 2. Results of matched local execution

| Outcome | Domain-owned Python | Local relational SQL reference |
|---|---:|---:|
| Fixture cases | 20 | 20 |
| Correct control status | 40 / 40 | 40 / 40 |
| Incorrect PASS when expected non-PASS | 0 | 0 |
| Incorrect FAIL when expected non-FAIL | 0 | 0 |
| Expected UNKNOWN returned | 11 / 11 | 11 / 11 |
| Correct scenario state / recommendation | 20 / 20 each | 20 / 20 each |
| Accelerated change drills | 5 / 5 | 5 / 5 |

The SQL path independently implements the two rule predicates, over the **same** source adjudication and normalized records, and uses the same scenario/decision model. Thus agreement cross-checks the predicates and data contract. It does not independently validate source adequacy or risk-model accuracy, nor represent a packaged commercial/self-hosted GRC platform. The tiny suite and author-defined labels are intentionally visible; these results do not generalize. No independent blind reviewer yet. The dataset digest is recorded in the benchmark JSON.

## 3. Risk and treatment: a concrete example

One scenario models a financially material unauthorized production change, with illustrative threat-event frequency triangular 1/3/7 per year, loss per event $80k/$220k/$600k, and different analyst-assumed conditional probabilities of material loss. 12,000 simulated years per state, deterministic seed, common random numbers. This simplified compound annual loss model is FAIR-inspired but is not a full FAIR factor decomposition, calibrated loss forecast or independent assessment.

Decision criterion: probability of annual aggregate loss exceeding $300k should be at most 15%. Synthetic annualized treatment cost $35k; hypothetical restored state is the effective state. All inputs are explicitly fictional; demonstrated control outcomes change the selected assumption, not a statistically estimated causal reduction. The output is advisory.

| Case | Access | Change | Modeled mean annual loss | P(annual loss > $300k) | Recommended action |
|---|---|---|---:|---:|---|
| F01 baseline alternative | PASS | PASS | $79,688 | 12.43% | Monitor |
| F04 degraded December | FAIL | FAIL | $409,119 | 53.26% | Recommend treatment |
| F05 later synthetic January retest | PASS | PASS | $79,688 | 12.43% | Monitor, propose finding closure subject to review |
| F06 incomplete HR evidence | UNKNOWN | PASS | $338,210 | 45.32% | Investigate; cannot accept |
| F11 valid exception | PASS | EXCEPTION | $197,712 | 29.21% | Review exception |

Against F04, a hypothetical effective treatment reduces modeled expected annual loss by $329,431 (rounded); after the illustrative $35,000 annualized cost, modeled net annual benefit is $294,431. This is a comparison of assumptions, not confirmed savings or advice to accept risk. F05 is a fictional later retest, not a real subsequent observation. The model deliberately does not sum the same loss scenario twice because two controls fail. Risk appetite and loss assumptions are challengeable, versioned and separately traceable to every decision.

Changing only the appetite threshold to 5% (M04) leaves the same effective-control evidence and loss distribution but changes MONITOR to ESCALATE_TREATMENT_OPTIONS. This illustrates why a control score and a risk decision are different objects.

## 4. Maintenance and portability

| Drill | Expected property | Both local paths |
|---|---|---|
| M01 | New compatible HR schema accepted; unsupported version abstains | Pass |
| M02 | Versioned freshness contract tightened to 8h, old green claim invalidated | Pass |
| M03 | Valid vs expired exception changes EXCEPTION → FAIL | Pass |
| M04 | Changed appetite alters recommendation without altering underlying control states or loss estimate | Pass |
| M05 | Restore portable JSON in a fresh directory; reject corruption and inconsistent re-sealed output | Pass |

These are accelerated simulated maintenance changes. No production service lifecycle, operator rotation, dependency emergency, real backups/RTO/RPO, security authorization or actual day-30/day-90 operating expense was observed. F05's future date is knowingly synthetic.

[Runtime observations](../reports/runtime-observations.json) contain five fresh-process runs per path/task, on this execution environment. They include startup, bundle writing and replay, or the full five-drill batch. Local machine seconds are not person-hours, audit durations or SaaS response times, and are not useful as vendor efficiency claims. Re-run with `python scripts/measure_runtime.py`; results will vary. The benchmark's deterministic report deliberately excludes these nondeterministic times.

## 5. Commercial and packaged self-hosted comparison

[Market benchmark evidence](market-benchmark-evidence.md) documents what published pricing, documentation, customer cases and a commissioned economic study support. The strongest paired price observation is Eramba Enterprise hosted vs self-hosted at €5,000 and €2,500 per year respectively (published list fees, not a quote). Exact scope, feature availability, deployment accuracy, setup costs and maintenance are unmeasured.

| Path | Results | Cost evidence | Maintenance evidence |
|---|---|---|---|
| Domain-owned prototype | Executed, 40/40 claims and 20/20 decisions | Zero additional license/service purchases for this local test; labor and production TCO unmeasured | 5/5 accelerated drills; future operating cost unmeasured |
| Local SQL reference | Executed, 40/40 claims and 20/20 decisions | Included stdlib; not a separate platform cost | 5/5 same drills |
| Eramba Enterprise self-hosted | NOT RUN | Published €2,500/year | Documented customer operating responsibility |
| Eramba Enterprise hosted | NOT RUN | Published €5,000/year | Documented provider hosting, updates, backups; customer domain operations remain |
| CISO Assistant Community self-hosted | NOT RUN | Published community license model, no actual ops cost | Docker-based deployment and owner duties described |
| Vanta SaaS | NOT RUN | No comparable quote | Custom test/API/export documentation; customer cases, not field trial measurements |

There was no Docker installation or authorized SaaS tenant available to conduct matched deployed trials. Treat NOT RUN as unmeasured, never a failed or inferior score. The [field protocol](../benchmark/field-protocol.md) and [capture template](../benchmark/field-results-template.json) specify matched task and maintenance observations to gather with actual access. We explicitly defer ranking or savings claims until those observations exist.

**Decision at this gate:** local feasibility demonstrated for a small assurance-to-risk workflow. Comparative commercial performance and total ownership cost not demonstrated. Continue only if actual comparison scope and access are available.
