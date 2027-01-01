"""Optional, pinned NovaTrust source experiment, isolated synthetic subset only.

Original NovaTrust source by Richard Dor (MIT). Not bundled; obtain the named
revision from its public repository. Only manifest-pinned files execute.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
from hashlib import sha256
from .experiment import ROOT,inputs,write
from .core import evaluate_case,seal

MANIFEST=ROOT/"benchmark/novatrust/source-manifest.json"
# Exactly the fields needed for a matched single-subject claim, plus diagnostics.
CASES=[
    {"id":"N01","employee_active":True,"enabled":True,"evidence":"current","expected":"PASS","cohort":"common_enabled_subject"},
    {"id":"N02","employee_active":False,"enabled":True,"evidence":"current","expected":"FAIL","cohort":"common_enabled_subject"},
    {"id":"N03","employee_active":False,"enabled":None,"evidence":"missing","expected":"UNKNOWN","cohort":"abstention_diagnostic"},
    {"id":"N04","employee_active":True,"enabled":True,"evidence":"stale_both","expected":"UNKNOWN","cohort":"abstention_diagnostic"},
    {"id":"N05","employee_active":False,"enabled":False,"evidence":"current","expected":None,"cohort":"non_equivalent_control_population"},
]

# This code imports the pinned, inspected original files in a fresh directory.
# It changes only synthetic records; no actual provider or credential is used.
RUNNER=r'''
import json,sys
from pathlib import Path
from collections import Counter
sys.path.insert(0,sys.argv[1])
from novatrust.contracts import load,DATA
from novatrust.core import evaluate
from copy import deepcopy
base=load(DATA/"orion.json")
original=evaluate(base)
remediated=deepcopy(base)
remediated["evidence"]["E11"]["value"]=False
def counts(report):return dict(Counter(r["status"] for r in report["results"]))
results=[]
for c in json.loads(sys.stdin.read()):
    d=deepcopy(base)
    d["people"]["P012"]["active"]=c["employee_active"]
    d["access"]["A01"]["privileged"]=True
    if c["evidence"]=="missing":
        d["evidence"].pop("E11")
    else:
        d["evidence"]["E11"]["value"]=c["enabled"]
        if c["evidence"]=="stale_both":d["evidence"]["E11"]["date"]="2026-12-10"
    r=next(x for x in evaluate(d)["results"] if x["control"]=="CTL01")
    results.append({"id":c["id"],"status":r["status"],"receipt":r["receipt"],"subject":r["subject"]})
print(json.dumps({"baseline":counts(original),"retest":counts(evaluate(remediated)),"cases":results}))
'''


def nova_run(checkout):
    manifest=json.loads(MANIFEST.read_text())
    with tempfile.TemporaryDirectory(prefix="nova-reference-") as temporary:
        dst=Path(temporary)
        for name,digest in manifest["files"].items():
            path=Path(checkout)/name
            data=path.read_bytes()
            if sha256(data).hexdigest()!=digest["sha256"]:
                raise ValueError(f"Pinned file mismatch: {name}")
            target=dst/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        # No installation and no package from the unverified checkout. Existing
        # jsonschema dependency is required; the copied code is hash-pinned.
        run=subprocess.run([sys.executable,"-I","-c",RUNNER,str(dst/"src")],input=json.dumps(CASES),
                           cwd=dst,capture_output=True,text=True,timeout=30,check=True)
        return json.loads(run.stdout)


def own_case(c):
    data=inputs()
    base=next(x for x in data["workload"] if x["id"]=="F01")
    base["id"]=c["id"];base["period_end"]="2026-12-15T00:00:00Z"
    base["as_of"]="2026-12-15T23:59:59Z"
    for src in base["sources"].values():
        src.update(period_end=base["period_end"],observed_at="2026-12-15T01:00:00Z",collected_at=base["as_of"])
    base["sources"]["hr"]["records"]=[{"id":"H01","employee_id":"P012","status":"active" if c["employee_active"] else "terminated"}]
    base["sources"]["iam"]["records"]=[{"id":"A01","employee_id":"P012","enabled":c["enabled"],"privileged":True,"kind":"human"}]
    if c["evidence"]=="missing":base["sources"].pop("iam")
    if c["evidence"]=="stale_both":base["sources"]["iam"]["observed_at"]="2026-12-10T01:00:00Z"
    for src in base["sources"].values():
        src["expected_count"]=len(src["records"])
        src["digest"]=seal({k:v for k,v in src.items() if k!="digest"})
    # Ignore unrelated CM-001: its workload is not mapped to NovaTrust CTL01.
    return next(r for r in evaluate_case(base,data["catalog"]) if r["control_id"]=="AC-001")


def run(checkout):
    observed=nova_run(checkout)
    assert observed["baseline"]=={"PASS":6,"FAIL":3,"UNKNOWN":1}
    assert observed["retest"]=={"PASS":7,"FAIL":2,"UNKNOWN":1}
    by_id={x["id"]:x for x in observed["cases"]}
    rows=[]
    for c in CASES:
        own=own_case(c);peer=by_id[c["id"]];expected=c["expected"]
        rows.append({**c,"domain_owned":own["result"],"novatrust":peer["status"],
                     "domain_receipt":own["receipt_id"],"novatrust_reason":peer["receipt"],
                     "match_expected":None if expected is None else own["result"]==peer["status"]==expected})
    return {"label":"EXECUTED PINNED SOURCE SUBSET; no full-platform equivalence, efficiency or TCO claim",
            "source_manifest":json.loads(MANIFEST.read_text()),"novatrust_baseline":observed["baseline"],
            "novatrust_retest":observed["retest"],"cases":rows,
            "common_enabled_subjects":2,"diagnostics":2,"non_equivalent":1,
            "all_scored_matched":all(r["match_expected"] for r in rows if r["expected"] is not None),
            "human_effort":None,"platform_comparison":"NOT_RUN"}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("checkout",type=Path)
    a=p.parse_args();r=run(a.checkout);write(ROOT/"reports/novatrust-reference.json",r)
    print(f"NovaTrust baseline/retest {r['novatrust_baseline']} / {r['novatrust_retest']}")
    print(f"Two equivalent enabled-subject cases and two diagnostics: {r['all_scored_matched']}; disabled subject not equivalent")
    raise SystemExit(0 if r["all_scored_matched"] else 1)
