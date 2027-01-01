"""Population scaling against an authored oracle. No external providers."""
import argparse, time, tracemalloc
from collections import Counter
from .core import seal, evaluate_case
from .experiment import ROOT, inputs, write
from .sql_reference import sql_rule

SIZES=(50,500,5000,25000)
SEED=20261231  # Selection rules below are deterministic; no real identities.


def source(name,rows):
    o={"source":name,"schema_version":1,"scope":"ledger-production","period_start":"2026-12-01T00:00:00Z",
       "period_end":"2026-12-31T00:00:00Z","observed_at":"2026-12-31T01:00:00Z",
       "collected_at":"2026-12-31T12:00:00Z","collector":"synthetic-scale-generator",
       "complete":True,"expected_count":len(rows),"records":rows}
    return dict(o,digest=seal(o))


def generate(n,variant="mixed"):
    if type(n) is not int or not 2<=n<=25000 or variant not in {"clean","mixed","missing"}:
        raise ValueError("supported size 2 through 25,000 and clean/mixed/missing")
    hr=[];iam=[];changes=[]
    # Every generated row is eligible and each identity is unambiguous.
    # Designated indices establish expected failures independently of the evaluator.
    for i in range(n):
        e=f"E-{i:06d}";a=f"A-{i:06d}";c=f"C-{i:06d}"
        leaver=variant=="mixed" and i%101==0
        self_review=variant=="mixed" and i%113==0
        hr.append({"id":"HR-"+e,"employee_id":e,"status":"terminated" if leaver else "active"})
        iam.append({"id":a,"employee_id":e,"enabled":True,"privileged":True,"kind":"human"})
        changes.append({"id":c,"author":e,"approver":e if self_review else f"E-{(i+1)%n:06d}",
                        "approved_at":"2026-12-12T09:00:00Z","executed_at":"2026-12-12T10:00:00Z"})
    case={"id":f"S-{n}-{variant}","scope":"ledger-production","description":"Generated synthetic population",
          "period_start":"2026-12-01T00:00:00Z","period_end":"2026-12-31T00:00:00Z","as_of":"2026-12-31T12:00:00Z",
          "sources":{k:source(k,v) for k,v in [("hr",hr),("iam",iam),("changes",changes),("exceptions",[])]}}
    if variant=="missing":
        case["sources"]["hr"]["complete"]=False
        s=case["sources"]["hr"];s["digest"]=seal({k:v for k,v in s.items() if k!="digest"})
    return case


def oracle(n,variant):
    return {"AC-001":{"status":"UNKNOWN" if variant=="missing" else "FAIL" if variant=="mixed" else "PASS",
                      "failed":{f"A-{i:06d}" for i in range(0,n,101)} if variant=="mixed" else set(),
                      "coverage":0 if variant=="missing" else n},
            "CM-001":{"status":"FAIL" if variant=="mixed" else "PASS",
                      "failed":{f"C-{i:06d}" for i in range(0,n,113)} if variant=="mixed" else set(),
                      "coverage":n}}


def score(receipts,expected):
    out={}
    for r in receipts:
        e=expected[r["control_id"]];s=r["subjects"]
        observed={v["subject"] for v in s if v["outcome"]=="FAIL"}
        out[r["control_id"]]={"status":r["result"],"expected_status":e["status"],"observed_subjects":len(s),
                              "expected_subjects":e["coverage"],"failed_subjects":len(observed),
                              "expected_failed_subjects":len(e["failed"]),
                              "match":r["result"]==e["status"] and observed==e["failed"] and len(s)==e["coverage"]
                              and len({x["subject"] for x in s})==len(s)}
    return out


def run(sizes=SIZES,measure=False):
    rows=[];catalog=inputs()["catalog"]
    for n in sizes:
        for variant in ("clean","mixed","missing"):
            case=generate(n,variant);expected=oracle(n,variant)
            for backend in ("python","sqlite"):
                if measure:tracemalloc.start()
                t=time.perf_counter()
                receipts=evaluate_case(case,catalog,sql_rule if backend=="sqlite" else None)
                elapsed=time.perf_counter()-t
                peak=None
                if measure:
                    _,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
                value=score(receipts,expected)
                row={"population":n,"variant":variant,"backend":backend,"dataset_digest":seal(case),"controls":value,
                    "match":all(v["match"] for v in value.values())}
                if measure:row.update(elapsed_seconds=round(elapsed,5),python_traced_peak_bytes=peak)
                rows.append(row)
    return {"label":"SYNTHETIC POPULATION; no real operational scalability or SaaS timing claim",
            "seed_label":SEED,"machine_measurements":measure,"rows":rows,
            "all_match":all(r["match"] for r in rows)}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--measure",action="store_true")
    p.add_argument("--sizes",type=int,nargs="+",default=list(SIZES));a=p.parse_args()
    result=run(a.sizes,a.measure);out="scale-runtime.json" if a.measure else "scale-results.json"
    write(ROOT/"reports"/out,result);print(f"{len(result['rows'])} runs; all matched: {result['all_match']}")
    raise SystemExit(0 if result["all_match"] else 1)
