"""Versioned original obligation contracts. Synthetic approvals only.

Inspired by common-control engineering patterns, including NovaTrust's B1 design.
No external frameworks or licensed text are embedded. This is not compliance advice.
"""
from copy import deepcopy
from .core import seal, utc, verify_control_receipt
from .experiment import ROOT, inputs, assess, read, write

TABLES = ("sources", "requirements", "applicability", "objectives", "mappings",
          "implementations", "procedures")
RELATIONS = {"equal", "subset", "superset", "intersects", "supports", "none", "unspecified"}
SCOPES = {"ledger-production", "ai-triage-production"}


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def key(row):
    return f"{row['id']}@{row['revision']}"


def index(rows):
    require(isinstance(rows, list), "Registry must be a list")
    result = {}
    for row in rows:
        require(isinstance(row, dict) and isinstance(row.get("id"), str) and row["id"]
                and "@" not in row["id"] and type(row.get("revision")) is int
                and row["revision"] > 0, "Invalid registry identity")
        ref = key(row)
        require(ref not in result, "Duplicate registry revision")
        require(row.get("lifecycle") in {"draft", "active", "retired"}, "Invalid lifecycle")
        require(row.get("rights") == "original_public_synthetic", "Only original synthetic data permitted")
        result[ref] = row
    groups = {}
    for row in rows:
        groups.setdefault(row["id"], []).append(row)
    for history in groups.values():
        ordered = sorted(history, key=lambda r: r["revision"])
        require([r["revision"] for r in ordered] == list(range(1, len(ordered)+1)),
                "Revision gap")
        require(all(r["lifecycle"] != "retired" for r in ordered[:-1]),
                "Retired identities cannot be revived")
    return result


def current(rows):
    """Latest non-draft revision; a pending draft cannot replace an active record."""
    out = {}
    for r in sorted(rows, key=lambda x: x["revision"]):
        if r["lifecycle"] != "draft":
            out[r["id"]] = r
    return out


def resolve(tables, table, ref):
    require(ref in tables[table], f"Unresolved {table} reference")
    return tables[table][ref]


def active(r, now):
    return (r["lifecycle"] == "active" and utc(r["effective"]) <= now
            and (r["expires"] is None or now < utc(r["expires"])))


def reachable_active(tables, heads, table, ref, now):
    row = resolve(tables, table, ref)
    top = heads[table].get(row["id"])
    # Superseded references require review instead of silently rebinding.
    return top is not None and key(top) == ref and active(row, now)


def validate(model, previous=None):
    require(model.get("schema_version") == 2 and model.get("synthetic") is True
            and set(model) == {"schema_version","synthetic","authorities",*TABLES}, "Unsupported contract")
    authorities = model["authorities"]
    require(isinstance(authorities, dict) and all(isinstance(a, dict) and
        a.get("role") == "mapping_reviewer" and type(a.get("active")) is bool
        and isinstance(a.get("scopes"), list) and set(a["scopes"]) <= SCOPES
        for a in authorities.values()), "Invalid fictional authority registry")
    tabs = {t:index(model[t]) for t in TABLES}
    ids = {}
    for t in TABLES:
        for row in model[t]:
            require(ids.setdefault(row["id"], t) == t, "Identity reused across registries")
            require(utc(row["effective"]) < utc(row["expires"]) if row["expires"] is not None else True,
                    "Invalid effective interval")
    for r in model["sources"]:
        require(r["source_kind"] == "fictional_internal" and r["edition"] and r["title"]
                and r["reference_family"], "Source is not an original profile")
    for r in model["requirements"]:
        resolve(tabs, "sources", r["source"])
        require(r["statement"] and r["native_id"] and r["scope"] in SCOPES, "Invalid requirement")
        p = r["period"]
        require(p == "case" or (isinstance(p,list) and len(p)==2 and utc(p[0])<utc(p[1])),
                "Invalid period contract")
    require(len({(r["source"],r["native_id"],r["revision"]) for r in model["requirements"]}) ==
            len(model["requirements"]), "Duplicate requirement reference")
    for a in model["applicability"]:
        r = resolve(tabs,"requirements",a["requirement"])
        require(a["scope"] == r["scope"] and a["state"] in
                {"applicable","not_applicable","conditional","undetermined"}
                and a["rationale"] and a["basis"] == "fictional_internal", "Invalid applicability")
        require(a["reviewer"] in authorities and a["scope"] in authorities[a["reviewer"]]["scopes"],
                "Unrecognized applicability reviewer")
    for o in model["objectives"]:
        require(o["statement"] and o["owner"] and o["control_id"], "Invalid objective")
    for m in model["mappings"]:
        o = resolve(tabs,"objectives",m["objective"])
        r = resolve(tabs,"requirements",m["requirement"])
        require(m["relation"] in RELATIONS and m["direction"]=="objective_to_requirement"
                and m["rationale"] and m["scope"]==r["scope"], "Invalid mapping semantics")
        require(m["review"] in {"candidate","reviewed","rejected"}, "Invalid review status")
        if m["review"] == "reviewed":
            a = authorities.get(m["reviewer"], {})
            require(m["reviewer"] != o["owner"] and a.get("role")=="mapping_reviewer"
                    and m["scope"] in a.get("scopes",[]) and m["reviewed_at"]
                    and m["relation"] != "unspecified"
                    and utc(m["effective"]) <= utc(m["reviewed_at"]), "Invalid mapping review")
        else:
            require(m["reviewer"] is None and m["reviewed_at"] is None, "Unreviewed mapping has approval metadata")
    for i in model["implementations"]:
        o=resolve(tabs,"objectives",i["objective"])
        require(i["scope"] in SCOPES and i["control_id"]==o["control_id"]
                and type(i["control_version"]) is int and i["control_version"]>0
                and i["control_digest"]==seal(i["control_definition"]) and i["owner"]==o["owner"], "Invalid implementation")
        c=i["control_definition"]
        require(c["id"]==i["control_id"] and c["version"]==i["control_version"] and c["scope"]==i["scope"] and c["owner"]==i["owner"], "Inconsistent control binding")
    for p in model["procedures"]:
        i=resolve(tabs,"implementations",p["implementation"])
        c=i["control_definition"]
        require(p["scope"]==i["scope"] and p["test"]==c["test"] and p["required_sources"]==c["required_sources"]
                and p["max_age_hours"]==c["max_age_hours"] and p["control_digest"]==i["control_digest"],
                "Invalid procedure")
    if previous is not None:
        prior=validate(previous)
        for t in TABLES:
            for ref,row in prior[t].items():
                require(tabs[t].get(ref)==row, "Prior revision changed or omitted")
    return tabs


def make_contract(catalog, profiles):
    """Turn the original v1 fixture into separate, original v2 records."""
    def row(id, **fields):
        return {"id":id,"revision":1,"lifecycle":"active","rights":"original_public_synthetic",
                "effective":"2026-10-01T00:00:00Z","expires":None,**fields}
    out={"schema_version":2,"synthetic":True,"authorities":{
        "FIXTURE-ASSURANCE":{"role":"mapping_reviewer","active":True,"scopes":sorted(SCOPES)}}}
    out.update({t:[] for t in TABLES})
    for p in profiles["profiles"]:
        out["sources"].append(row("SRC-"+p["id"], source_kind="fictional_internal",
            title=p["title"],edition="2026-original-1", reference_family=p["family"],
            reference_url=p["source"], note="Original obligations, not official standard content"))
    for c in catalog["controls"]:
        cid=c["id"]
        out["objectives"].append(row("OBJ-"+cid,statement=c["assertion"],owner=c["owner"],control_id=cid))
        out["implementations"].append(row("IMP-"+cid,objective="OBJ-"+cid+"@1",scope=c["scope"],
            owner=c["owner"],control_id=cid,control_version=c["version"],control_digest=seal(c),control_definition=deepcopy(c)))
        out["procedures"].append(row("PROC-"+cid,implementation="IMP-"+cid+"@1",scope=c["scope"],
            test=c["test"],required_sources=c["required_sources"],max_age_hours=c["max_age_hours"],control_digest=seal(c)))
    for c in profiles["claims"]:
        cid=c["id"]; rid="REQ-"+cid+"@1"
        out["requirements"].append(row("REQ-"+cid,source="SRC-"+c["profile"]+"@1",native_id=cid,
            statement=c["statement"],scope=c["scope"],period=c["period"]))
        out["applicability"].append(row("APP-"+cid,requirement=rid,scope=c["scope"],state="applicable",
            basis="fictional_internal",rationale="Assumed applicable within fictional service boundary",
            reviewer="FIXTURE-ASSURANCE"))
        if c["control"]:
            out["mappings"].append(row("MAP-"+cid,objective="OBJ-"+c["control"]+"@1",requirement=rid,
                scope=c["scope"],direction="objective_to_requirement",
                relation={"exact":"equal","partial":"subset"}[c["mapping"]],
                rationale="Authored claim equivalence within stated scope and period; partial is not sufficient.",
                review="reviewed",reviewer="FIXTURE-ASSURANCE",reviewed_at="2026-10-02T00:00:00Z"))
    validate(out)
    return out


def evaluate(model, case, receipts):
    tabs=validate(model)
    heads={t:current(model[t]) for t in TABLES}
    now=utc(case["as_of"])
    rows=[]
    def is_current(t,ref):return reachable_active(tabs,heads,t,ref,now)
    def receipt_ok(r):
        return r.get("receipt_id")==seal({k:v for k,v in r.items() if k!="receipt_id"})
    for req in sorted(heads["requirements"].values(),key=lambda r:r["id"]):
        if not active(req,now):
            continue
        rid=key(req)
        status="NOT_ASSESSED";reason="No reviewed mapping";linked=None
        mapping_ref=implementation_ref=procedure_ref=None
        period=([case["period_start"],case["period_end"]] if req["period"]=="case" else req["period"])
        apps=[a for a in heads["applicability"].values() if a["requirement"]==rid and active(a,now)]
        mappings=[m for m in heads["mappings"].values() if m["requirement"]==rid and active(m,now)]
        app=apps[0] if len(apps)==1 else None
        if not is_current("sources",req["source"]):
            status,reason="UNKNOWN","Source edition is not current; review required"
        elif not app or not model["authorities"].get(app["reviewer"],{}).get("active"):
            status,reason="NOT_ASSESSED","Applicability requires a unique, active review"
        elif app["state"]!="applicable":
            status,reason=("NOT_APPLICABLE" if app["state"]=="not_applicable" else "NOT_ASSESSED"),app["state"]
        elif len(mappings)>1:
            status,reason="UNKNOWN","Multiple mappings require explicit adjudication"
        elif mappings:
            m=mappings[0];mapping_ref=key(m)
            reviewer=model["authorities"].get(m["reviewer"],{})
            if m["review"]!="reviewed" or not reviewer.get("active") or utc(m["reviewed_at"])>now:
                status,reason="NOT_ASSESSED","Mapping not approved at assessment time"
            elif not is_current("objectives",m["objective"]):
                status,reason="UNKNOWN","Objective revision requires review"
            elif m["relation"]!="equal":
                status,reason=("PARTIAL_NOT_ASSESSED" if m["relation"] in {"subset","superset","intersects","supports"}
                               else "NOT_ASSESSED"),"Non-equivalent relation needs an explicit scoped test"
            else:
                imps=[i for i in heads["implementations"].values()
                      if i["objective"]==m["objective"] and i["scope"]==req["scope"] and active(i,now)]
                imp=imps[0] if len(imps)==1 else None
                if imp:
                    implementation_ref=key(imp)
                    procedures=[p for p in heads["procedures"].values()
                        if p["implementation"]==implementation_ref and active(p,now)]
                    proc=procedures[0] if len(procedures)==1 else None
                    if proc:
                        procedure_ref=key(proc)
                        rs=[r for r in receipts if r["control_id"]==imp["control_id"]
                            and r["control_version"]==imp["control_version"] and r["control_digest"]==imp["control_digest"]
                            and r["scope"]==req["scope"] and r["case_id"]==case["id"]
                            and r["as_of"]==case["as_of"] and [r["period_start"],r["period_end"]]==period and receipt_ok(r)
                            and [e["source"] for e in r["evidence"]]==proc["required_sources"]
                            and verify_control_receipt(case,imp["control_definition"],r)]
                        if len(rs)==1:
                            r=rs[0];linked=r["receipt_id"];status=r["result"];reason=r["reason"]
                if linked is None:
                    status,reason="UNKNOWN","No unique current implementation/procedure and matching intact receipt"
        rows.append({"claim_id":req["native_id"],"source":req["source"],"requirement":rid,
                     "applicability":key(app) if app else None,"mapping":mapping_ref,
                     "implementation":implementation_ref,"procedure":procedure_ref,"scope":req["scope"],
                     "period":period,"status":status,"reason":reason,"eligible_receipt":linked})
    eligible=[r["eligible_receipt"] for r in rows if r["eligible_receipt"]]
    return {"case":case["id"],"contract_digest":seal(model),"claims":rows,
            "eligible_claims":len(eligible),"unique_eligible_receipts":len(set(eligible))}


def demo():
    data=inputs()
    model=make_contract(data["catalog"],read(ROOT/"fixtures/framework_profiles.json"))
    cases=[evaluate(model,c,assess(c,data["catalog"],data["model"])["receipts"]) for c in data["workload"]]
    return model,{"label":"SYNTHETIC REVIEW; no real framework or human approval",
                  "contract_digest":seal(model),"cases":cases}


if __name__=="__main__":
    model,report=demo()
    write(ROOT/"fixtures/assurance_contracts.json",model)
    write(ROOT/"reports/contract-evaluation.json",report)
    print(f"{len(report['cases'])} cases, {len(model['requirements'])} original obligations; "
          f"{report['cases'][0]['eligible_claims']} eligible claims, {report['cases'][0]['unique_eligible_receipts']} receipts in baseline")
