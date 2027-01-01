"""Independent analytic check and illustrative risk-model sensitivity."""
from copy import deepcopy
from .experiment import inputs,assess,ROOT,write
from .risk import _simulation,decision
from .core import canonical

def mean3(values):
    return sum(values)/3

def analytic_mean(model,state):
    """E[compound annual loss] under the stated independent expectations."""
    return mean3(model["threat_events_per_year"])*mean3(model["conditional_loss_probability"][state])*mean3(model["loss_per_event"])

def run():
    d=inputs();m=d["model"];c=d["catalog"];case=d["workload"][3]
    receipts=assess(case,c,m)["receipts"]
    sim=_simulation(canonical(m).decode())
    checks=[]
    for state in ("effective","exception","degraded","uncertain"):
        expected=analytic_mean(m,state);observed=sim[state]["mean_annual_loss"]
        # Relative tolerance is a reproducible diagnostic, not a confidence interval.
        err=abs(observed-expected)/expected if expected else abs(observed)
        checks.append({"state":state,"analytic_mean":round(expected,2),"simulated_mean":observed,
                       "relative_error":round(err,6),"within_5_percent":err<=.05})
    variants=[]
    def evaluate(label,context,model):
        z=decision(case,receipts,model,c)
        variants.append({"id":label,"changed_assumption":context,"recommendation":z["recommendation"],
                         "current_mean":z["current"]["mean_annual_loss"],"post_treatment_mean":z["assumed_post_treatment"]["mean_annual_loss"],
                         "current_exceedance":z["current"]["p_exceed_appetite"],"post_treatment_exceedance":z["assumed_post_treatment"]["p_exceed_appetite"],
                         "appetite":z["appetite"]["max_exceedance_probability"],"annualized_cost":z["annualized_treatment_cost"],
                         "expected_avoided_loss":z["expected_loss_avoided"],"net_benefit":z["illustrative_net_annual_benefit"]})
    evaluate("S01","Baseline authored assumptions",m)
    x=deepcopy(m);x["treatment"]["annualized_cost"]=400000;evaluate("S02","Annual treatment cost = USD 400,000",x)
    x=deepcopy(m);x["risk_appetite"]["max_exceedance_probability"]=.10;evaluate("S03","Maximum exceedance probability = 10%",x)
    x=deepcopy(m);x["conditional_loss_probability"]["effective"]=[.10,.16,.22];evaluate("S04","Less effective assumed treatment: conditional loss [10%,16%,22%]",x)
    x=deepcopy(m);x["threat_events_per_year"]=[.1,.3,.7];evaluate("S05","Lower assumed threat-event rate range [0.1,0.3,0.7]",x)
    repeats=[]
    for seed in (20261231,20270101,20270102):
        x=deepcopy(m);x["seed"]=seed
        z=decision(case,receipts,x,c)
        repeats.append({"seed":seed,"simulated_degraded_mean":z["current"]["mean_annual_loss"],
                        "exceedance":z["current"]["p_exceed_appetite"],"recommendation":z["recommendation"]})
    return {"label":"Illustrative assumptions, no calibration or investment recommendation; seed variation is not a model-uncertainty interval",
            "assumption":"Independent annual frequency, per-event loss and state-specific susceptibility distributions; common random numbers across states.",
            "analytic_checks":checks,"variants":variants,"seed_repeats":repeats,
            "all_analytic_checks_match":all(r["within_5_percent"] for r in checks)}

if __name__=="__main__":
    report=run();write(ROOT/"reports/risk-sensitivity.json",report)
    print(f"{sum(r['within_5_percent'] for r in report['analytic_checks'])}/{len(report['analytic_checks'])} analytic means within diagnostic tolerance; {len(report['variants'])} assumption scenarios")
    raise SystemExit(0 if report["all_analytic_checks_match"] else 1)
