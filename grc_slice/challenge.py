"""Deterministic defensive regression challenges on fictional local inputs."""
from copy import deepcopy
from .core import seal,evaluate_case
from .experiment import inputs,assess,ROOT,read,write
from .sql_reference import sql_rule
from . import risk,contracts,review

def reseal(record,field):
    return dict(record,**{field:seal({k:v for k,v in record.items() if k!=field})})

def run():
    d=inputs();c=d["catalog"];m=d["model"]
    by={x["id"]:x for x in d["workload"]};base=by["F01"];failed=by["F04"]
    a=assess(base,c,m);b=assess(failed,c,m)
    graph=contracts.make_contract(c,read(ROOT/"fixtures/framework_profiles.json"))
    results=[]
    def check(id,title,expected,actual):
        results.append({"id":id,"challenge":title,"expected":expected,"observed":actual,"match":expected==actual})
    def rejected(fn):
        try:fn()
        except (ValueError,KeyError,TypeError,StopIteration):return "REJECTED"
        return "ACCEPTED"
    flipped=deepcopy(b["receipts"]);flipped[0]["result"]="PASS";flipped[0]=reseal(flipped[0],"receipt_id")
    def claim(receipts):
        return next(x["status"] for x in contracts.evaluate(graph,failed,receipts)["claims"] if x["claim_id"]=="IS-01")
    check("A01","Re-sealed result contradicts the trusted raw fixture", "UNKNOWN",claim(flipped))
    check("A02","Risk evaluation receives another case's receipts","REJECTED",rejected(lambda:risk.decision(failed,a["receipts"],m,c)))
    check("A03","Risk evaluation receives only one required control","REJECTED",rejected(lambda:risk.decision(base,a["receipts"][:1],m,c)))
    check("A04","Risk evaluation receives repeated receipt","REJECTED",rejected(lambda:risk.decision(base,[a["receipts"][0]]*2,m,c)))
    check("A05","Re-sealed result contradicts raw fixture at decision layer","REJECTED",rejected(lambda:risk.decision(failed,flipped,m,c)))
    # Near boundary approval; both backends must compare full UTC microseconds.
    for id,approved,expected in (("A06","2026-12-10T12:00:00.000100Z","PASS"),
                                ("A07","2026-12-10T12:00:00.000200Z","FAIL"),
                                ("A08","2026-12-10T12:00:00.000300Z","FAIL")):
        f=deepcopy(base);s=f["sources"]["changes"];row=s["records"][0]
        row.update(approved_at=approved,executed_at="2026-12-10T12:00:00.000200Z")
        s.update(records=[row],expected_count=1);f["sources"]["changes"]=reseal(s,"digest")
        outcomes=[evaluate_case(f,c,backend)[1]["result"] for backend in (None,sql_rule)]
        check(id,"Approval timestamp "+{"A06":"before","A07":"equal to","A08":"after"}[id]+" execution within one millisecond",
              [expected,expected],outcomes)
    f=deepcopy(base);f["sources"]["hr"]["schema_version"]=True
    f["sources"]["hr"]=reseal(f["sources"]["hr"],"digest")
    check("A09","Boolean source schema is not integer version 1","UNKNOWN",evaluate_case(f,c)[0]["result"])
    c2=deepcopy(c);c2["controls"][0].update(test="independent_approval",required_sources=["changes","exceptions"])
    check("A10","Access identifier cannot silently execute change predicate","REJECTED",rejected(lambda:evaluate_case(base,c2)))
    bad=deepcopy(m);bad["treatment"]["annualized_cost"]=float("nan")
    check("A11","Non-finite annual treatment cost","REJECTED",rejected(lambda:risk.validate(bad)))
    f=deepcopy(b["findings"][0]);f["condition"]="PASS"
    check("A12","Invalid finding context cannot obtain synthetic review","REJECTED",
          rejected(lambda:review.issue(b,f,"FIXTURE-RISK-OWNER","TEMPORARY_EXCEPTION","2027-01-01T00:00:00Z","2027-01-07T00:00:00Z","Fixture")))
    check("A13","Duplicate eligible receipts cannot be chosen arbitrarily","UNKNOWN",claim(b["receipts"]+[b["receipts"][0]]))
    missing=deepcopy(base);missing["sources"].pop("hr")
    check("A14","Missing source does not become PASS", "UNKNOWN",evaluate_case(missing,c)[0]["result"])
    retest=assess(by["F05"],c,m)["receipts"][0]
    check("A15","Closure requires raw retest and catalogue, not a receipt alone","REJECTED",
          rejected(lambda:review.issue(b,b["findings"][0],"FIXTURE-REVIEWER","APPROVE_CLOSURE",
                  "2027-01-31T13:00:00Z","2027-02-28T00:00:00Z","Fixture",retest)))
    # A consistency seal does not assert source provenance. A completely changed,
    # internally coherent input is a new dataset, not a verified real observation.
    return {"label":"Authored synthetic defensive regression challenges; not penetration testing or independently authenticated evidence",
            "all_match":all(r["match"] for r in results),"cases":results}

if __name__=="__main__":
    report=run();write(ROOT/"reports/assurance-challenges.json",report)
    print(f"{sum(r['match'] for r in report['cases'])}/{len(report['cases'])} challenges matched")
    raise SystemExit(0 if report["all_match"] else 1)
