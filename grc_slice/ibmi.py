"""Synthetic IBM i effective-authority evidence contract (not an authority resolver).

No actual system, credentials, commands, customer data or live scans.
Inputs model an independently collected, completed effective-authority inventory.
"""
from copy import deepcopy
from .core import seal,utc
from .risk import decision
from .experiment import ROOT,inputs,write

SCOPE="ibmi-ledger-production"
CONTROL={"id":"IBMI-AC-001","version":1,"scope":SCOPE,
         "owner":"IBM i Platform Control Owner","title":"Effective ledger write authority matches documented approvals",
         "assertion":"Every observed identity with effective write authority to the fictional ledger has a current, matching authorization; indirect paths require evidence too.",
         "max_age_hours":48,"required_sources":["effective_authority","authorization_registry"]}
ASOF="2026-12-31T12:00:00Z"
PERIOD=["2026-12-01T00:00:00Z","2026-12-31T00:00:00Z"]
OBJECT="SYNTHETIC/LEDGER"
EXPECTED={"I01":"PASS","I02":"FAIL","I03":"UNKNOWN","I04":"UNKNOWN","I05":"FAIL","I06":"UNKNOWN","I07":"FAIL","I08":"UNKNOWN"}


def seal_source(s):s["digest"]=seal({k:v for k,v in s.items() if k!="digest"})

def envelope(name,records):
    s={"source":name,"schema_version":1,"scope":SCOPE,"period":PERIOD[:],"observed_at":"2026-12-31T01:00:00Z",
       "collected_at":ASOF,"complete":True,"expected_count":len(records),"records":records}
    seal_source(s);return s


def cases():
    auth=[{"id":"R1","principal":"P1","object":OBJECT,"permission":"write","approved_by":"CONTROL-OWNER",
           "valid_from":"2026-12-01T00:00:00Z","valid_until":"2027-01-31T00:00:00Z"}]
    paths=[{"id":"G1","principal":"P1","object":OBJECT,"path_kind":"direct","effective_write":True,"resolution":"complete"},
           {"id":"G2","principal":"P2","object":OBJECT,"path_kind":"group","effective_write":False,"resolution":"complete"},
           {"id":"G3","principal":"P3","object":OBJECT,"path_kind":"adopted","effective_write":False,"resolution":"complete"}]
    base={"scope":SCOPE,"period":PERIOD[:],"as_of":ASOF,
          "sources":{"effective_authority":envelope("effective_authority",paths),
                     "authorization_registry":envelope("authorization_registry",auth)}}
    def edit(id,desc,fn=None):
        c=deepcopy(base);c.update(id=id,description=desc)
        if fn:fn(c["sources"])
        for s in c["sources"].values():seal_source(s)
        return c
    return [
        edit("I01","Authorized direct authority; group and adopted path resolved without effective write."),
        edit("I02","Unapproved effective write through a resolved group path.",lambda s:s["effective_authority"]["records"][1].update(effective_write=True)),
        edit("I03","An adopted-authority path remains unresolved.",lambda s:s["effective_authority"]["records"][2].update(resolution="unresolved",effective_write=None)),
        edit("I04","Authority inventory completeness cannot be established.",lambda s:s["effective_authority"].update(complete=False)),
        edit("I05","An authorized direct writer no longer has a current approval.",lambda s:s["authorization_registry"]["records"][0].update(valid_until="2026-12-30T00:00:00Z")),
        edit("I06","Correctly sealed authority snapshot is for another scope.",lambda s:s["effective_authority"].update(scope="ibmi-test")),
        edit("I07","Known unapproved group-path writer plus separate unresolved adopted path.",lambda s:(s["effective_authority"]["records"][1].update(effective_write=True),s["effective_authority"]["records"][2].update(resolution="unresolved",effective_write=None))),
        edit("I08","Complete inventory has no observed effective ledger writers; no operating conclusion.",lambda s:s["effective_authority"]["records"][0].update(effective_write=False)),
    ]


def assess_source(case,name):
    s=case["sources"].get(name)
    checks={}
    try:
        checks["integrity"]=s["digest"]==seal({k:v for k,v in s.items() if k!="digest"})
        checks["context"]=s["scope"]==case["scope"]==SCOPE and s["period"]==case["period"] and s["source"]==name
        obs,col,asof=map(utc,(s["observed_at"],s["collected_at"],case["as_of"]))
        checks["freshness"]=utc(case["period"][1])<=obs<=col<=asof and (asof-obs).total_seconds()<=48*3600
        rows=s["records"]
        checks["coverage"]=s["complete"] is True and type(s["expected_count"]) is int and s["expected_count"]==len(rows)
        checks["shape"]=s["schema_version"]==1 and isinstance(rows,list) and len({r["id"] for r in rows})==len(rows)
        for r in rows:
            if not all(isinstance(r[k],str) and r[k] for k in ("id","principal","object")):raise ValueError("invalid identity")
            if r["object"]!=OBJECT:raise ValueError("unexpected object")
            if name=="effective_authority":
                if (r["path_kind"] not in ("direct","group","adopted","special_authority")
                    or r["resolution"] not in ("complete","unresolved")
                    or (r["resolution"]=="complete" and type(r["effective_write"]) is not bool)
                    or (r["resolution"]=="unresolved" and r["effective_write"] is not None)):
                    raise ValueError("invalid authority observation")
            else:
                if r["permission"]!="write" or not isinstance(r["approved_by"],str) or not r["approved_by"] or utc(r["valid_from"])>=utc(r["valid_until"]):
                    raise ValueError("invalid authorization")
        if all(checks.values()):return {"source":name,"digest":s["digest"],"status":"ADEQUATE","criteria":checks,"records":rows}
    except (KeyError,ValueError,TypeError,AttributeError):
        checks["shape"]=False
    return {"source":name,"digest":s.get("digest") if isinstance(s,dict) else None,
            "status":"INSUFFICIENT","criteria":checks,"records":[]}


def evaluate(case):
    evidence=[assess_source(case,n) for n in CONTROL["required_sources"]]
    outcomes=[]
    if all(e["status"]=="ADEQUATE" for e in evidence):
        grants,approvals=[e["records"] for e in evidence];now=utc(case["as_of"])
        for g in grants:
            if g["resolution"]=="unresolved":
                outcomes.append({"subject":g["id"],"principal":g["principal"],"path":g["path_kind"],"result":"UNKNOWN","reason":"Effective authority not resolved"})
            elif g["effective_write"]:
                authorized=any(a["principal"]==g["principal"] and a["object"]==g["object"]
                    and a["approved_by"]!=g["principal"] and utc(a["valid_from"])<=now<utc(a["valid_until"]) for a in approvals)
                outcomes.append({"subject":g["id"],"principal":g["principal"],"path":g["path_kind"],"result":"PASS" if authorized else "FAIL",
                                 "reason":"Current matching authorization" if authorized else "No current matching independent authorization"})
    observed={r["result"] for r in outcomes}
    result="FAIL" if "FAIL" in observed else "UNKNOWN" if "UNKNOWN" in observed or not observed else "PASS"
    obj={"case_id":case["id"],"control_id":CONTROL["id"],"scope":SCOPE,"control_version":1,"control_digest":seal(CONTROL),
         "period_start":case["period"][0],"period_end":case["period"][1],"as_of":case["as_of"],"result":result,
         "subjects":outcomes,"evidence":evidence,"review_status":"AWAITING_INDEPENDENT_REVIEW",
         "reason":"Synthetic resolved-path inventory; not an IBM i effective authority computation"}
    receipt=dict(obj,receipt_id=seal(obj))
    model=deepcopy(inputs()["model"]);model.update(id="RS-IBMI-001",scope=SCOPE,
        scenario="Unapproved effective authority permits a financially significant ledger modification on a fictional IBM i service.",
        assumptions="Illustrative borrowed loss assumption ranges; no measured IBM i loss, privilege effectiveness, or calibration.")
    # Unknown path remains visible even if another path demonstrates a known failure.
    d=decision(case,[receipt],model)
    if "UNKNOWN" in observed and "FAIL" in observed:
        d={k:v for k,v in d.items() if k!="decision_id"}
        d["recommendation"]="INVESTIGATE_AND_TREAT_KNOWN_FAILURE"
        d["unresolved_paths"]=[x["subject"] for x in outcomes if x["result"]=="UNKNOWN"]
        d["decision_id"]=seal(d)
    return {"case":case["id"],"description":case["description"],"receipt":receipt,"decision":d,
            "expected":EXPECTED[case["id"]],"match":result==EXPECTED[case["id"]]}


def demo():
    fs=cases()
    results=[evaluate(c) for c in fs]
    return {"label":"SYNTHETIC IBM i domain example; no native authority calculation or live controls",
            "control":CONTROL,"inputs":fs,"results":results,"all_match":all(r["match"] for r in results)}


if __name__=="__main__":
    report=demo();write(ROOT/"reports/ibmi-assurance.json",report)
    print(f"{sum(r['match'] for r in report['results'])}/{len(report['results'])} synthetic cases match")
    raise SystemExit(0 if report["all_match"] else 1)
