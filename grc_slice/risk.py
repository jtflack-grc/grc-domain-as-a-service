"""Transparent, FAIR-inspired (not full FAIR), compound annual loss simulation."""
from functools import lru_cache
from math import exp, isfinite
from random import Random
from .core import seal,utc,valid_text

def range3(x, probability=False):
    if len(x)!=3 or any(type(v) not in (int,float) or not isfinite(v) or v<0 for v in x) or not x[0]<=x[1]<=x[2] or (probability and x[2]>1):
        raise ValueError("Invalid triangular estimate")
    return x

def validate(model):
    if not all(valid_text(model.get(k)) for k in ("id","scope","scenario","assumptions")) or type(model.get("version")) is not int or model["version"]<1 or type(model.get("seed")) is not int:
        raise ValueError("Invalid scenario identity or seed")
    if model.get("currency")!="USD":
        raise ValueError("Fixture model supports USD only")
    range3(model["threat_events_per_year"]);range3(model["loss_per_event"])
    if model["threat_events_per_year"][2]>100: raise ValueError("Fixture model rate exceeds supported bound")
    if set(model["conditional_loss_probability"])!={"effective","degraded","exception","uncertain"}: raise ValueError("Missing state assumptions")
    for x in model["conditional_loss_probability"].values(): range3(x,True)
    if any(a>b for a,b in zip(model["conditional_loss_probability"]["effective"],model["conditional_loss_probability"]["degraded"])):
        raise ValueError("Effective state cannot exceed degraded state probabilities")
    if type(model["trials"]) is not int or not 100<=model["trials"]<=100000: raise ValueError("Invalid simulation trial count")
    if model["time_horizon_years"]!=1 or model["treatment"]["assumed_post_treatment_state"]!="effective": raise ValueError("Unsupported horizon or target")
    a=model["risk_appetite"]
    if any(type(x) not in (int,float) or not isfinite(x) or x<0 for x in (a["max_exceedance_probability"],a["annual_loss_threshold"],model["treatment"]["annualized_cost"])) or a["max_exceedance_probability"]>1: raise ValueError("Invalid decision inputs")

def triangle(rng,x): return rng.triangular(x[0],x[2],x[1])
def poisson(rng,rate):
    lim=exp(-rate);p=1.0;k=0
    while p>lim:
        p*=rng.random();k+=1
    return max(0,k-1)

@lru_cache(maxsize=16)
def _simulation(model_json):
    import json
    m=json.loads(model_json); validate(m)
    rng=Random(m["seed"]); states=m["conditional_loss_probability"]
    draws={s:[] for s in states}
    # All states see the same frequency, event uniform and loss draws.
    # Separate state probabilities use one common uniform per trial.
    for _ in range(m["trials"]):
        n=poisson(rng,triangle(rng,m["threat_events_per_year"]))
        u=rng.random()
        def quantile(x):
            from math import sqrt
            a,b,c=x
            if c==a:return a
            return a+sqrt(u*(b-a)*(c-a)) if u<(b-a)/(c-a) else c-sqrt((1-u)*(c-b)*(c-a))
        probabilities={s:quantile(x) for s,x in states.items()}
        annual={s:0.0 for s in states}
        for _ in range(n):
            v=rng.random(); loss=triangle(rng,m["loss_per_event"])
            for s,p in probabilities.items():
                if v<p: annual[s]+=loss
        for s,v in annual.items():draws[s].append(v)
    def summary(v):
        v=sorted(v);n=len(v);threshold=m["risk_appetite"]["annual_loss_threshold"]
        def q(p):return round(v[min(n-1,max(0,int(p*n+0.999999)-1))],2)
        return {"mean_annual_loss":round(sum(v)/n,2),"p50":q(.5),"p90":q(.9),"p95":q(.95),
                "p_exceed_appetite":round(sum(x>threshold for x in v)/n,6),
                "exceedance_curve":[{"loss":x,"probability":round(sum(a>x for a in v)/n,6)} for x in (0,100000,200000,300000,500000,1000000,2000000)]}
    return {s:summary(v) for s,v in draws.items()}

def state_for(receipts):
    results={r["result"] for r in receipts}
    # Preserve an observed failure when another claim lacks evidence. The
    # degraded estimate is a scenario assumption, not an upper bound.
    if "FAIL" in results:return "degraded"
    if "UNKNOWN" in results:return "uncertain"
    if "EXCEPTION" in results:return "exception"
    if results=={"PASS"}:return "effective"
    raise ValueError("Unexpected result state")
def decision(case,receipts,model,catalog=None):
    from .core import canonical
    validate(model)
    # A fixed lab model has a known control population. Neither missing controls
    # nor receipts from another assessment can silently produce MONITOR.
    expected={"RS-001":{"AC-001","CM-001"},"RS-IBMI-001":{"IBMI-AC-001"}}.get(model["id"])
    period=case.get("period") or [case["period_start"],case["period_end"]]
    if not expected or len(receipts)!=len(expected) or {r.get("control_id") for r in receipts}!=expected:
        raise ValueError("Missing, duplicate or unexpected scenario control receipt")
    if case["scope"]!=model["scope"] or not utc(period[0])<utc(period[1])<=utc(case["as_of"]):
        raise ValueError("Risk and assessment contexts diverge")
    for r in receipts:
        if (r.get("scope")!=model["scope"] or r.get("case_id")!=case["id"] or
            [r.get("period_start"),r.get("period_end")]!=period or r.get("as_of")!=case["as_of"] or
            r.get("result") not in {"PASS","FAIL","UNKNOWN","EXCEPTION"} or
            r.get("receipt_id")!=seal({k:v for k,v in r.items() if k!="receipt_id"})):
            raise ValueError("Receipt integrity or assessment context mismatch")
    if model["id"]=="RS-001":
        from .core import validate_catalog,verify_control_receipt
        if catalog is None:
            from .experiment import inputs
            catalog=inputs()["catalog"]
        validate_catalog(catalog)
        definitions={c["id"]:c for c in catalog["controls"]}
        digest=seal(catalog)
        if any(r["catalog_digest"]!=digest or r["catalog_version"]!=catalog["catalog_version"]
            or not verify_control_receipt(case,definitions[r["control_id"]],r) for r in receipts):
            raise ValueError("Receipt does not replay against supplied case and catalogue")
    s=state_for(receipts)
    sim=_simulation(canonical(model).decode())
    current,target=sim[s],sim["effective"]
    cost=model["treatment"]["annualized_cost"]; appetite=model["risk_appetite"]["max_exceedance_probability"]
    avoided=round(current["mean_annual_loss"]-target["mean_annual_loss"],2)
    failed=[r["control_id"] for r in receipts if r["result"]=="FAIL"]
    unresolved=[r["control_id"] for r in receipts if r["result"] in ("UNKNOWN","EXCEPTION")]
    if failed and any(r["result"]=="UNKNOWN" for r in receipts): action="INVESTIGATE_AND_TREAT_KNOWN_FAILURE"
    elif s=="uncertain": action="INVESTIGATE"
    elif s=="exception": action="REVIEW_EXCEPTION"
    elif s=="degraded":
        action="RECOMMEND_TREATMENT" if avoided>cost and target["p_exceed_appetite"]<=appetite else "ESCALATE_TREATMENT_OPTIONS"
    else: action="MONITOR" if current["p_exceed_appetite"]<=appetite else "ESCALATE_TREATMENT_OPTIONS"
    obj={"case":case["id"],"risk_id":model["id"],"scenario":model["scenario"],"risk_model_version":model["version"],"risk_model_digest":seal(model),
         "receipt_ids":[r["receipt_id"] for r in receipts],"known_failed_controls":failed,"unresolved_controls":unresolved,"assumed_state":s,"conditional_probability":model["conditional_loss_probability"][s],
         "current":current,"assumed_post_treatment":target,"annualized_treatment_cost":cost,"expected_loss_avoided":avoided,
         "illustrative_net_annual_benefit":round(avoided-cost,2),"appetite":model["risk_appetite"],
         "current_exceeds_appetite":current["p_exceed_appetite"]>appetite,
         "recommendation":action,"approval":"NOT_GRANTED; human review required",
         "limitations":model["assumptions"]}
    return dict(obj,decision_id=seal(obj))
