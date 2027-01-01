"""Score a separately recorded, authorized matched product trial.

Validates declared record shape and pinned input; cannot authenticate external
proofs or substitute for independent evidence review. Template NOT_RUN never
produces a numeric product score. Keep actual product credentials/data private.
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from grc_slice.experiment import inputs,score,read
from grc_slice.core import seal
from grc_slice.field import quality_gate,total_cost

def evaluate(record,data):
    if record.get("status")!="EXECUTED":
        return {"status":"NOT_RUN","score":None}
    meta=record["metadata"]
    if meta.get("dataset_digest")!=seal(data) or meta.get("authorized_trial") is not True:
        raise ValueError("Trial must declare authorization and the exact workload digest")
    if not all(isinstance(meta.get(k),str) and meta[k].strip() for k in ("product","edition","version","ownership_mode","configuration_reference","scope","independent_reviewer")):
        raise ValueError("Missing comparison metadata")
    if meta["scope"]!=data["model"]["scope"]:raise ValueError("Trial scope must match pinned scenario")
    feedback=[];unsupported_passes=0;review_disagreements=0
    converted=[]
    for c in record["cases"]:
        claims=c["controls"]
        if set(claims)!={"AC-001","CM-001"} or not all(v in ("PASS","FAIL","UNKNOWN","EXCEPTION") for v in claims.values()):
            raise ValueError("Invalid control states")
        if not c.get("proof_reference") or not c.get("source_trace") or c.get("evidence_context_reviewed") is not True:
            raise ValueError("Each result needs independently reviewed evidence context; a review of insufficient evidence is still a review.")
        sufficient=c.get("sufficiency_by_control",{})
        if set(sufficient)!={"AC-001","CM-001"} or not all(v in ("ADEQUATE","INSUFFICIENT") for v in sufficient.values()):
            raise ValueError("Record reviewer evidence sufficiency separately from product status")
        if type(c.get("review_disagreement")) is not bool or c.get("risk_model_reference")!=seal(data["model"]):
            raise ValueError("Record independent reviewer disagreement and risk model reference for every case")
        review_disagreements+=c["review_disagreement"]
        for control,status in claims.items():
            if status=="PASS" and sufficient[control]!="ADEQUATE":
                unsupported_passes+=1;feedback.append({"case":c["id"],"control":control,"issue":"PASS_WITH_INSUFFICIENT_REVIEWED_EVIDENCE"})
        converted.append({"case":c["id"],"receipts":[{"control_id":k,"result":v} for k,v in claims.items()],
                          "decision":{"assumed_state":c["risk_state"],"recommendation":c["risk_recommendation"]}})
    result=score(converted,data["expected"])
    def sum_or_unknown(rows,key):
        vals=[r.get(key) for r in rows]
        return round(sum(vals),3) if vals and all(type(x) in (int,float) and 0<=x<1e12 for x in vals) else None
    drills=record["maintenance"]
    covered={r["id"] for r in drills}
    if len(covered)!=len(drills) or not covered<={"M01","M02","M03","M04","M05"}:
        raise ValueError("Invalid maintenance record IDs")
    for r in drills:
        if type(r.get("pass")) is not bool or not r.get("proof_reference"):raise ValueError("Maintenance drill requires observed outcome and proof")
    gate=quality_gate(result,unsupported_passes,review_disagreements,drills)
    return {"quality_gate_passed":gate,"unsupported_passes":unsupported_passes,"review_disagreements":review_disagreements,
            "quality_feedback":feedback,"cost_model":total_cost(record.get("costs",{}),gate),
            "status":"DECLARED_EXECUTED_NOT_INDEPENDENTLY_VERIFIED_BY_SCRIPT","product":meta["product"],"edition":meta["edition"],
            "score":result,"maintenance":{"recorded":len(drills),"passed":sum(x["pass"] for x in drills)},
            "human_minutes":sum_or_unknown(record["cases"],"human_minutes"),
            "independent_review_minutes":sum_or_unknown(record["cases"],"independent_review_minutes"),
            "maintenance_human_minutes":sum_or_unknown(drills,"human_minutes"),
            "limitation":"Scores declared results against author-defined labels; evaluator does not verify the proof itself or establish comparable production cost."}
def main():
    p=argparse.ArgumentParser();p.add_argument("record");a=p.parse_args()
    try:r=evaluate(read(a.record),inputs())
    except (ValueError,KeyError,TypeError) as e:raise SystemExit(str(e)) from e
    print(json.dumps(r,indent=2))
if __name__=="__main__":main()
