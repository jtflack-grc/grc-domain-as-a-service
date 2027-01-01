"""Zero-cost field trial preparation and explicit cost comparability gates.

Produces separate operator task and reviewer answer files. Public fixtures mean
this reduces casual priming; it cannot guarantee genuine blinding.
"""
from copy import deepcopy
from math import isfinite
from random import Random
from .experiment import inputs,ROOT,read,write
from .core import seal

COST_KEYS=("setup_hours","loaded_labor_rate","annual_license","annual_infrastructure",
           "annual_operator_hours","annual_review_hours","annual_maintenance_hours",
           "other_recurring_cost","exit_cost")

def packet(data,seed=20270101):
    """No expected statuses or descriptive hints in operator packet."""
    cases=deepcopy(data["workload"])
    Random(seed).shuffle(cases)
    index={};tasks=[]
    for i,case in enumerate(cases,1):
        opaque=f"T{i:02d}"
        original=case.pop("id");case.pop("description")
        index[opaque]=original
        tasks.append(dict(case,id=opaque))
    task={"label":"Synthetic operator packet, no expected labels; public source fixtures prevent assured blinding",
          "dataset_digest":seal(data),"catalog":data["catalog"],"model":data["model"],
          "tasks":tasks}
    labels={r["id"]:r for r in data["expected"]["cases"]}
    key={"label":"Reviewer-only working copy: keep separate during operator execution",
         "dataset_digest":seal(data),"operator_packet_digest":seal(task),
         "answers":[dict(labels[original],id=opaque,original_id=original) for opaque,original in index.items()]}
    return task,key

def quality_gate(result,unsupported_passes,review_disagreements,drills):
    """Strict preregistered research gate; no claims of independent verification."""
    return (result["correct_claims"]==result["claims"]==40 and result["correct_decisions"]==result["cases"]==20
        and result["correct_states"]==20 and result["false_passes"]==0 and unsupported_passes==0
        and review_disagreements==0 and len(drills)==5 and all(r["pass"] is True for r in drills))

def total_cost(costs,quality_ok,years=3):
    if type(years) is not int or years<=0:raise ValueError("Positive whole-year horizon required")
    if not quality_ok:return {"status":"QUALITY_GATE_NOT_MET","total":None}
    if costs.get("scope_gaps")!=[]:return {"status":"UNRESOLVED_SCOPE","total":None}
    if not isinstance(costs.get("currency"),str) or costs["currency"] not in ("EUR","USD"):
        return {"status":"MISSING_CURRENCY","total":None}
    if not isinstance(costs.get("price_source"),str) or not costs["price_source"].strip():
        return {"status":"MISSING_COST_PROVENANCE","total":None}
    if any(type(costs.get(k)) not in (int,float) or not isfinite(costs[k]) or costs[k]<0 for k in COST_KEYS):
        return {"status":"INCOMPLETE_COSTS","total":None}
    setup=costs["setup_hours"]*costs["loaded_labor_rate"]
    recurring=costs["annual_license"]+costs["annual_infrastructure"]+costs["other_recurring_cost"]+costs["loaded_labor_rate"]*sum(costs[k] for k in ("annual_operator_hours","annual_review_hours","annual_maintenance_hours"))
    return {"status":"DECLARED_COST_MODEL_ONLY","currency":costs["currency"],"years":years,
            "setup":round(setup,2),"annual_recurring":round(recurring,2),"exit":costs["exit_cost"],
            "total":round(setup+years*recurring+costs["exit_cost"],2)}

def readiness():
    data=inputs();task,key=packet(data)
    return {"label":"Planned external comparator, not executed. Opaque labels reduce casual priming only.",
            "dataset_digest":seal(data),"operator_packet_digest":seal(task),"reviewer_packet_digest":seal(key),
            "tasks":len(task["tasks"]),"required_control_outcomes":40,"required_risk_recommendations":20,
            "maintenance_drills":5,"external_product_results":"NOT_RUN","operator_minutes":None,
            "annual_recurring_cost":None,"field_tco":None}

if __name__=="__main__":
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",type=Path,help="Directory outside repository for separate operator/reviewer copies");a=p.parse_args()
    write(ROOT/"reports/field-readiness.json",readiness())
    if a.output:
        if a.output.resolve().is_relative_to(ROOT):p.error("Generate operator and reviewer files outside the public repository")
        task,key=packet(inputs());write(a.output/"operator.json",task);write(a.output/"reviewer.json",key)
    print("20 opaque tasks prepared; external trial NOT_RUN")
