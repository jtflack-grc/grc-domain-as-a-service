"""Fictional human disposition ledger, separate from deterministic control results."""
from copy import deepcopy
from .core import seal, utc, verify_control_receipt
from .experiment import ROOT, inputs, assess, write

AUTHORITIES = {
    "FIXTURE-REVIEWER": {"role":"independent_assurance","active":True,"scopes":["ledger-production"]},
    "FIXTURE-RISK-OWNER":{"role":"risk_authority","active":True,"scopes":["ledger-production"]},
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def intact(record, field):
    return record.get(field)==seal({k:v for k,v in record.items() if k!=field})


def review_context(result, finding, authority, actor):
    require(finding in result["findings"],"Finding absent from originating assessment")
    candidates=[r for r in result["receipts"] if r["receipt_id"]==finding["receipt_id"]]
    require(len(candidates)==1,"No unique receipt")
    receipt=candidates[0]
    require(receipt["control_id"]==finding["control_id"] and receipt["scope"]==finding["scope"]
            and receipt["result"]==finding["condition"] and receipt["case_id"]==result["case"]
            and result["decision"]["case"]==result["case"],"Finding and proof do not share context")
    require(intact(receipt,"receipt_id") and intact(result["decision"],"decision_id"),"Invalid proof")
    require(finding["receipt_id"] in result["decision"]["receipt_ids"],"Risk decision not bound to receipt")
    return {"finding":finding,"receipt_id":receipt["receipt_id"],"decision_id":result["decision"]["decision_id"],
            "authority":authority,"actor":actor}


def issue(result, finding, actor, action, issued, expires, rationale, retest=None, authorities=AUTHORITIES, retest_case=None, catalog=None):
    """Simulated reviewer record. No identity verification or actual granting of authority."""
    a=authorities.get(actor,{})
    require(a.get("active") is True and finding["scope"] in a.get("scopes",[])
            and actor!=finding["owner"],"Fictional reviewer not eligible")
    require(isinstance(rationale,str) and rationale.strip() and utc(issued)<utc(expires),"Missing rationale or validity")
    old=next(r for r in result["receipts"] if r["receipt_id"]==finding["receipt_id"])
    require(utc(issued)>=utc(old["as_of"]),"Review predates evidence")
    context=review_context(result,finding,a,actor)
    if action=="TEMPORARY_EXCEPTION":
        require(a["role"]=="risk_authority" and old["result"] in {"FAIL","EXCEPTION"},
                "Only a known failure may receive temporary simulated disposition")
        require(retest is None,"Unexpected retest")
    elif action=="APPROVE_CLOSURE":
        require(a["role"]=="independent_assurance" and retest is not None and intact(retest,"receipt_id"),
                "Independent retest required")
        require(retest_case is not None and catalog is not None,"Raw retest fixture and catalogue required")
        controls=[c for c in catalog["controls"] if c["id"]==retest["control_id"]]
        require(len(controls)==1 and retest["catalog_digest"]==seal(catalog) and retest["catalog_version"]==catalog["catalog_version"]
                and verify_control_receipt(retest_case,controls[0],retest),"Retest must replay against supplied raw fixture")
        require(old["result"] in {"FAIL","EXCEPTION","UNKNOWN"} and retest["result"]=="PASS"
            and all(retest[k]==old[k] for k in ("scope","control_id","control_version","control_digest"))
            and utc(retest["period_start"])>=utc(old["period_end"])
            and utc(retest["as_of"])<=utc(issued),"Retest does not support closure")
    else:
        raise ValueError("Unsupported disposition")
    obj={"synthetic":True,"finding_key":finding["finding_key"],"scope":finding["scope"],"actor":actor,
         "action":action,"issued":issued,"expires":expires,"rationale":rationale,
         "prior_receipt":old["receipt_id"],"retest_receipt":retest["receipt_id"] if retest else None,
         "risk_decision":result["decision"]["decision_id"],"context_digest":seal(context)}
    return dict(obj,review_id=seal(obj))


def adjudicate(result,finding,record,as_of,retest=None,authorities=AUTHORITIES,retest_case=None,catalog=None):
    """Evaluate an authored review record; never alter the original receipt or risk recommendation."""
    status="OPEN_REVIEW_REQUIRED";reason="No disposition recorded"
    if record:
        try:
            require(intact(record,"review_id"),"Review digest changed")
            reconstructed=issue(result,finding,record["actor"],record["action"],record["issued"],
                                record["expires"],record["rationale"],retest,authorities,retest_case,catalog)
            require(record==reconstructed,"Review context changed")
            t=utc(as_of)
            require(t>=utc(record["issued"]),"Review not yet effective")
            if t>=utc(record["expires"]):
                status,reason="REOPENED","Review validity ended"
            elif record["action"]=="TEMPORARY_EXCEPTION":
                status,reason="TEMPORARY_EXCEPTION","Fictional disposition; observed failure remains"
            else:
                status,reason="CLOSED_IN_SIMULATION","Independent fictional retest review"
        except (ValueError,KeyError,StopIteration,TypeError) as e:
            status,reason="OPEN_REVIEW_REQUIRED","Review invalid or no longer applicable: "+str(e)
    return {"finding_key":finding["finding_key"],"observed_condition":finding["condition"],
            "historical_receipt":finding["receipt_id"],"review_id":record.get("review_id") if record else None,
            "as_of":as_of,"disposition":status,"reason":reason,
            "authority":"SIMULATION ONLY; no actual risk acceptance or closure"}


def demo():
    data=inputs()
    rs={c["id"]:assess(c,data["catalog"],data["model"]) for c in data["workload"] if c["id"] in ("F04","F05","F06")}
    old,new=rs["F04"],rs["F05"]
    retest_case=next(c for c in data["workload"] if c["id"]=="F05")
    f=old["findings"][0]
    retest=next(r for r in new["receipts"] if r["control_id"]==f["control_id"])
    waiver=issue(old,f,"FIXTURE-RISK-OWNER","TEMPORARY_EXCEPTION","2027-01-01T00:00:00Z",
                 "2027-01-07T00:00:00Z","Synthetic recovery window; failure remains open for monitoring.")
    closure=issue(old,f,"FIXTURE-REVIEWER","APPROVE_CLOSURE","2027-01-31T13:00:00Z",
                  "2027-02-28T00:00:00Z","Synthetic independent review of later complete passing receipts.",retest,retest_case=retest_case,catalog=data["catalog"])
    return {"label":"FICTIONAL review events; not actual approvals","historical_receipt":f["receipt_id"],
            "records":[waiver,closure],"events":[
                adjudicate(old,f,None,"2026-12-31T12:00:00Z"),
                adjudicate(old,f,waiver,"2027-01-02T00:00:00Z"),
                adjudicate(old,f,waiver,"2027-01-07T00:00:00Z"),
                adjudicate(old,f,closure,"2027-02-01T00:00:00Z",retest,retest_case=retest_case,catalog=data["catalog"])],
            "risk_recommendation_unchanged":old["decision"]["recommendation"]}


if __name__=="__main__":
    r=demo();write(ROOT/"reports/human-review.json",r)
    print(" → ".join(x["disposition"] for x in r["events"]))
