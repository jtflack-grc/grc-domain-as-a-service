"""Matched local experiment; no external system, vendor tenant, or API called."""
from copy import deepcopy
from pathlib import Path
from .core import evaluate_case, seal
from .risk import decision
from .sql_reference import sql_rule
import json, tempfile

ROOT=Path(__file__).resolve().parents[1]
def read(p):return json.loads(Path(p).read_text())
def write(p,data):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,indent=2,sort_keys=True,ensure_ascii=False)+"\n")
def inputs(root=ROOT):
    return {k:read(root/"fixtures"/f"{p}.json") for k,p in [("catalog","catalog"),("model","risk_model"),("workload","workload"),("expected","expected")]}
def assess(case,catalog,model,backend="python"):
    if backend not in ("python","sqlite"):raise ValueError("Unsupported backend")
    receipts=evaluate_case(case,catalog,sql_rule if backend=="sqlite" else None)
    findings=[]
    for receipt in receipts:
        if receipt["result"] in ("FAIL","UNKNOWN","EXCEPTION"):
            item={"finding_key":seal({"scope":receipt["scope"],"control":receipt["control_id"]}),
                  "scope":receipt["scope"],"control_id":receipt["control_id"],"receipt_id":receipt["receipt_id"],
                  "condition":receipt["result"],"state":"OPEN_REVIEW_REQUIRED",
                  "owner":next(c["owner"] for c in catalog["controls"] if c["id"]==receipt["control_id"]),
                  "reason":receipt["reason"]}
            findings.append(item)
    return {"case":case["id"],"description":case["description"],"receipts":receipts,"findings":findings,"decision":decision(case,receipts,model,catalog)}
def bundle(data,backend="python"):
    # Full immutable-by-convention inputs and receipts in portable JSON.
    # Hashes catch a changed bundle, not forgery by someone able to reseal it.
    results=[assess(x,data["catalog"],data["model"],backend) for x in data["workload"]]
    obj={"schema_version":1,"label":"SYNTHETIC_RESEARCH_ONLY","backend":backend,
         "inputs":data,"results":results}
    # One explicit chronological, simulated degraded-to-remediated pair; other
    # cases are independent alternatives rather than a continuous time series.
    indexed={x["case"]:x for x in results}
    if "F04" in indexed and "F05" in indexed:
        old,new=indexed["F04"],indexed["F05"]
        transitions=[]
        from .core import utc
        for f in old["findings"]:
            prior=next(x for x in old["receipts"] if x["control_id"]==f["control_id"])
            later=next(x for x in new["receipts"] if x["control_id"]==f["control_id"])
            eligible=prior["scope"]==later["scope"] and prior["control_version"]==later["control_version"] and prior["control_digest"]==later["control_digest"] and utc(later["period_start"])>=utc(prior["period_end"]) and later["result"]=="PASS"
            transitions.append({"finding_key":f["finding_key"],"prior_receipt":prior["receipt_id"],"retest_receipt":later["receipt_id"],
                "disposition":"PROPOSE_CLOSURE_PENDING_REVIEW" if eligible else "KEEP_OPEN",
                "approval":"NOT_GRANTED"})
        obj["synthetic_retest"]={"from":"F04","to":"F05","transitions":transitions}
    return dict(obj,bundle_digest=seal(obj))
def verify(b):
    if b.get("schema_version")!=1:return False
    try:
        obj={k:v for k,v in b.items() if k!="bundle_digest"}
        return b["bundle_digest"]==seal(obj) and b==bundle(b["inputs"],b["backend"])
    except (KeyError,TypeError,ValueError,AttributeError,OverflowError):return False
def score(results, expected):
    labels={e["id"]:e for e in expected["cases"]}
    if len(labels)!=len(expected["cases"]) or len(results)!=len(labels) or {x["case"] for x in results}!=set(labels):
        raise ValueError("Incomplete or duplicate benchmark case set")
    records=[]; controls=correct=false_pass=false_fail=unknown_correct=unknown_expected=state_correct=decision_correct=0
    for r in results:
        e=labels[r["case"]];actual={x["control_id"]:x["result"] for x in r["receipts"]}
        if set(actual)!={"AC-001","CM-001"} or len(r["receipts"])!=2:raise ValueError("Incomplete control population")
        for k,v in actual.items():
            controls+=1;correct+=v==e[k];false_pass+=v=="PASS" and e[k]!="PASS";false_fail+=v=="FAIL" and e[k]!="FAIL";unknown_expected+=e[k]=="UNKNOWN";unknown_correct+=v==e[k]=="UNKNOWN"
        d=r["decision"];state_correct+=d["assumed_state"]==e["state"];decision_correct+=d["recommendation"]==e["decision"]
        records.append({"id":r["case"],"expected_controls":{k:e[k] for k in actual},"actual_controls":actual,
                        "expected_state":e["state"],"state":d["assumed_state"],"expected_decision":e["decision"],"decision":d["recommendation"],
                        "match":all(actual[k]==e[k] for k in actual) and d["assumed_state"]==e["state"] and d["recommendation"]==e["decision"]})
    return {"cases":len(results),"claims":controls,"correct_claims":correct,"false_passes":false_pass,"false_fails":false_fail,
            "expected_unknowns":unknown_expected,"correct_unknowns":unknown_correct,"correct_states":state_correct,
            "correct_decisions":decision_correct,"rows":records}
def maintenance(data,backend):
    """Accelerated, versioned change drills: not day-30/day-90 field operation."""
    base=deepcopy(data["workload"][0]);c=deepcopy(data["catalog"]);m=deepcopy(data["model"])
    def check(case=base,cat=c,model=m):
        a=assess(case,cat,model,backend)
        return [x["result"] for x in a["receipts"]],a["decision"]["recommendation"],a["decision"]["current"]["mean_annual_loss"]
    results=[]
    before=check()
    # The workload includes explicit compatible and incompatible producer revisions.
    v2=check(next(x for x in data["workload"] if x["id"]=="F18"))
    unknown=check(next(x for x in data["workload"] if x["id"]=="F19"))
    results.append({"id":"M01","operation":"HR source adapter v2 and unsupported v99",
                    "expected":"v2 preserves baseline statuses; v99 abstains",
                    "observed":{"v2":v2[0],"v99":unknown[0]},"pass":v2[0]==before[0] and unknown[0]==["UNKNOWN","PASS"]})
    revised=deepcopy(c);revised["catalog_version"]="1.1.0";revised["controls"][0]["version"]=2;revised["controls"][0]["max_age_hours"]=8
    new=check(cat=revised)
    results.append({"id":"M02","operation":"Tightened evidence freshness contract 48h to 8h (AC-001 rev 2)",
                    "expected":"same input becomes UNKNOWN rather than retaining old green status","observed":new[0],"pass":new[0]==["UNKNOWN","PASS"]})
    good=check(next(x for x in data["workload"] if x["id"]=="F11"))
    stale=check(next(x for x in data["workload"] if x["id"]=="F12"))
    results.append({"id":"M03","operation":"Change exception validity at execution",
                    "expected":"valid EXCEPTION becomes FAIL on expired variant","observed":[good[0],stale[0]],"pass":good[0][1]=="EXCEPTION" and stale[0][1]=="FAIL"})
    revised_model=deepcopy(m);revised_model["version"]=2;revised_model["risk_appetite"]["max_exceedance_probability"]=.05
    after=check(model=revised_model)
    results.append({"id":"M04","operation":"Risk appetite revision only",
                    "expected":"control status and mean loss unchanged; recommendation changes","observed":{"before":before,"after":after},
                    "pass":before[0]==after[0] and before[2]==after[2] and after[1]=="ESCALATE_TREATMENT_OPTIONS"})
    b=bundle(data,backend)
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/"export.json";write(p,b);restored=read(p)
        restored_ok=verify(restored)
        tampered=deepcopy(restored);tampered["results"][0]["receipts"][0]["result"]="FAIL"
        corrupt_rejected=not verify(tampered)
        tampered["bundle_digest"]=seal({k:v for k,v in tampered.items() if k!="bundle_digest"})
        resealed_rejected=not verify(tampered)
    results.append({"id":"M05","operation":"Portable export, clean-directory reconstruction and corrupt/resealed-output rejection",
                    "expected":"restore replays; corrupted and inconsistent resealed outputs rejected","observed":{"restore":restored_ok,"corruption_rejected":corrupt_rejected,"inconsistent_reseal_rejected":resealed_rejected},
                    "pass":restored_ok and corrupt_rejected and resealed_rejected})
    return results

def run(data):
    a=bundle(data,"python");b=bundle(data,"sqlite")
    return {"schema_version":1,"experiment":"20 fixture cases; 2 control claims each; one risk decision per case",
            "ground_truth":"Author-defined fixture labels, no blind or independent reviewer",
            "dataset_digest":seal(data),"comparators":[
                {"name":"Domain-owned Python","status":"EXECUTED","score":score(a["results"],data["expected"]),"maintenance":maintenance(data,"python")},
                {"name":"Local relational SQL cross-check","status":"EXECUTED_REFERENCE_ONLY","score":score(b["results"],data["expected"]),"maintenance":maintenance(data,"sqlite"),"boundary":"Shares source adjudication and loss model; not an independently deployed self-hosted GRC product"},
                {"name":"Eramba Enterprise self-hosted","status":"NOT_RUN","score":None,"maintenance":None,"reason":"No authenticated isolated installation or container runtime available; documentation and published pricing only"},
                {"name":"Eramba Enterprise hosted","status":"NOT_RUN","score":None,"maintenance":None,"reason":"No authorized product tenant; documentation and published pricing only"},
                {"name":"Vanta managed SaaS","status":"NOT_RUN","score":None,"maintenance":None,"reason":"No authorized tenant or plan confirmation; case studies and documentation only"},
                {"name":"CISO Assistant Community self-hosted","status":"NOT_RUN","score":None,"maintenance":None,"reason":"No installed Docker runtime; edition scope not yet verified in deployment"}
            ],"backend_control_disagreements":sum(1 for x,y in zip(a["results"],b["results"]) for p,q in zip(x["receipts"],y["receipts"]) if p["result"]!=q["result"]),
            "risk_examples":{x["case"]:x["decision"] for x in a["results"] if x["case"] in ("F01","F04","F05","F06","F11")},
            "measured_human_labor_hours":None,"day_30_day_90_operations":"NOT_RUN","third_party_product_test_results":"NOT_RUN"}
