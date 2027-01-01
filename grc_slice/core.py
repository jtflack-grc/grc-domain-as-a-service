"""AXIOM/NEXUS/SENTINEL/WARRANT: bounded, offline synthetic assurance."""
from datetime import datetime, timezone
from hashlib import sha256
import json

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()

def seal(value):
    return sha256(canonical(value)).hexdigest()

def utc(value):
    t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if t.tzinfo is None or t.utcoffset().total_seconds() != 0:
        raise ValueError("UTC timestamp required")
    return t

def valid_text(value):
    return isinstance(value, str) and bool(value.strip())

def validate_catalog(catalog):
    if type(catalog.get("schema_version")) is not int or catalog.get("schema_version") != 1 or not valid_text(catalog.get("catalog_version")):
        raise ValueError("Unsupported catalog schema")
    rules = {"active_privileged_owner": ["hr", "iam"], "independent_approval": ["changes", "exceptions"]}
    ids = set()
    if not catalog.get("controls"):
        raise ValueError("Empty catalog")
    for c in catalog["controls"]:
        if c["id"] in ids or not all(valid_text(c.get(k)) for k in ("id","scope","owner","assertion","test")):
            raise ValueError("Invalid/duplicate control")
        ids.add(c["id"])
        if {"AC-001":"active_privileged_owner","CM-001":"independent_approval"}.get(c["id"]) != c["test"] or rules.get(c["test"]) != c["required_sources"]:
            raise ValueError("Unknown rule or missing source contract")
        if type(c["version"]) is not int or c["version"] < 1 or type(c["max_age_hours"]) is not int or c["max_age_hours"] <= 0:
            raise ValueError("Invalid version or freshness")
    if ids != {"AC-001","CM-001"}:
        raise ValueError("Risk model requires AC-001 and CM-001")

def normalize(name, schema, records):
    """Source adapters validate shape; malformed rows never become false passes."""
    if type(schema) is not int or schema not in ({1,2} if name=="hr" else {1}):
        raise ValueError("unsupported source schema")
    result=[]
    for row in records:
        if not isinstance(row, dict) or not valid_text(row.get("id")):
            raise ValueError("invalid record identity")
        r={"id":row["id"]}
        if name=="hr":
            r.update(employee_id=row["employee_id" if schema==1 else "person_key"],
                     status=row["status" if schema==1 else "employment_state"])
            if not valid_text(r["employee_id"]) or r["status"] not in ("active","terminated"):
                raise ValueError("invalid HR identity/status")
        elif name=="iam":
            r.update({k:row[k] for k in ("employee_id","enabled","privileged","kind")})
            if not all(type(r[k]) is bool for k in ("enabled","privileged")) or r["kind"] not in ("human","service"):
                raise ValueError("invalid IAM state")
            if r["employee_id"] is not None and not valid_text(r["employee_id"]):
                raise ValueError("invalid owner identifier")
        elif name=="changes":
            r.update({k:row[k] for k in ("author","approver","approved_at","executed_at")})
            if not valid_text(r["author"]): raise ValueError("missing change author")
            utc(r["executed_at"])
            if r["approver"] is not None and not valid_text(r["approver"]): raise ValueError("invalid approver")
            if r["approved_at"] is not None: utc(r["approved_at"])
        elif name=="exceptions":
            r.update({k:row[k] for k in ("change_id","scope","approved_by","approved_at","expires_at")})
            if not all(valid_text(r[k]) for k in ("change_id","scope","approved_by")): raise ValueError("invalid exception")
            if utc(r["expires_at"]) <= utc(r["approved_at"]): raise ValueError("invalid exception validity")
        else: raise ValueError("unknown source")
        result.append(r)
    if len({r["id"] for r in result}) != len(result):
        raise ValueError("duplicate record identifier")
    return result

def adjudicate(case, control, name):
    """Automated sufficiency criteria, not a human approval or authenticity attestation."""
    s = case["sources"].get(name)
    def outcome(reason, rows=None, checks=None):
        return {"source":name,"digest":s.get("digest") if isinstance(s,dict) else None,
                "criteria":checks or {},"status":"ADEQUATE" if rows is not None else "INSUFFICIENT",
                "reason":reason,"normalized_rows":rows or []}
    if not isinstance(s,dict): return outcome("Missing source")
    checks={}
    try:
        checks["integrity"]=s.get("digest")==seal({k:v for k,v in s.items() if k!="digest"})
        checks["scope"]=s["source"]==name and s["scope"]==control["scope"]==case["scope"]
        checks["period"]=s["period_start"]==case["period_start"] and s["period_end"]==case["period_end"]
        as_of, obs, captured, end = map(utc,(case["as_of"],s["observed_at"],s["collected_at"],case["period_end"]))
        checks["freshness"]=end<=obs<=captured<=as_of and (as_of-obs).total_seconds()<=control["max_age_hours"]*3600
        checks["coverage"]=s["complete"] is True and isinstance(s["records"],list) and type(s["expected_count"]) is int and s["expected_count"]==len(s["records"])
        checks["collector_declared"]=valid_text(s["collector"])
        if not all(checks.values()):
            return outcome("Failed: "+", ".join(k for k,v in checks.items() if not v), checks=checks)
        rows=normalize(name,s["schema_version"],s["records"])
        checks["schema"]=True
        if name=="hr" and len({r["employee_id"] for r in rows})!=len(rows):
            return outcome("Ambiguous duplicate HR employee",checks=checks)
        if name=="changes" and any(not utc(case["period_start"])<=utc(r["executed_at"])<end for r in rows):
            return outcome("Change outside assessment period",checks=checks)
        return outcome("Required declared fixture criteria met; source authenticity/completeness not independently verified",rows,checks)
    except (KeyError,TypeError,ValueError,AttributeError,OverflowError) as e:
        return outcome("Invalid source shape or schema: "+str(e),checks=checks)

def access(rows):
    people={r["employee_id"]:r["status"] for r in rows["hr"]}
    eligible=[r for r in rows["iam"] if r["enabled"] and r["privileged"] and r["kind"]=="human"]
    if not eligible: return "UNKNOWN",[], "No observed eligible human account; no affirmative operating conclusion"
    results=[{"subject":r["id"],"outcome":"PASS" if people.get(r["employee_id"])=="active" else "FAIL",
              "reason":"Active linked employee" if people.get(r["employee_id"])=="active" else "No uniquely active linked employee"} for r in eligible]
    return ("FAIL" if any(x["outcome"]=="FAIL" for x in results) else "PASS"),results,"Reconciled eligible privileged human accounts"

def changes(rows, scope):
    results=[]
    for r in rows["changes"]:
        exec_at=utc(r["executed_at"])
        if r["approver"] and r["approver"]!=r["author"] and r["approved_at"] and utc(r["approved_at"])<exec_at:
            status,reason="PASS","Independent prior approval"
        else:
            x=[x for x in rows["exceptions"] if x["scope"]==scope and x["change_id"]==r["id"] and x["approved_by"]!=r["author"] and utc(x["approved_at"])<exec_at<utc(x["expires_at"])]
            status,reason=("EXCEPTION","Valid independently approved scoped exception: "+",".join(sorted(e["id"] for e in x))) if x else ("FAIL","No independent prior approval or valid exception")
        results.append({"subject":r["id"],"outcome":status,"reason":reason})
    if not results: return "UNKNOWN",[], "No observed executed change; no affirmative operating conclusion"
    status=next(s for s in ("FAIL","EXCEPTION","PASS") if any(x["outcome"]==s for x in results))
    return status,results,"Evaluated every observed in-period change"

def evaluate_control(case, control, catalog_version, catalog_digest, evaluator=None):
    """Evaluate a single bound implementation against the supplied raw fixture."""
    if utc(case["period_start"])>=utc(case["period_end"]) or utc(case["period_end"])>utc(case["as_of"]):
        raise ValueError("Invalid assessment interval")
    c=control
    evidence=[adjudicate(case,c,n) for n in c["required_sources"]]
    rows={e["source"]:e["normalized_rows"] for e in evidence}
    if any(e["status"]!="ADEQUATE" for e in evidence):
        status,subjects,reason="UNKNOWN",[],"Required evidence insufficient"
    else:
        rule=c["test"]
        if rule not in ("active_privileged_owner","independent_approval"):
            raise ValueError("Unknown rule")
        status,subjects,reason=(evaluator(rule,rows,c["scope"]) if evaluator else access(rows) if rule=="active_privileged_owner" else changes(rows,c["scope"]))
    proof={"case_id":case["id"],"control_id":c["id"],"control_version":c["version"],"catalog_version":catalog_version,
           "catalog_digest":catalog_digest,"control_digest":seal(c),
           "scope":c["scope"],"period_start":case["period_start"],"period_end":case["period_end"],"as_of":case["as_of"],
           "result":status,"reason":reason,"subjects":subjects,"evidence":evidence,
           "review_status":"AWAITING_INDEPENDENT_REVIEW","authority":"advisory; synthetic evidence only"}
    return dict(proof,receipt_id=seal(proof))


def verify_control_receipt(case,control,receipt):
    """Replay original fixtures, not external claims. Digest is consistency, not authenticity.

    Catalogue metadata is taken from the candidate; callers must independently
    pin a catalogue if its identity (rather than the implementation) matters.
    Accept either documented local deterministic rule backend.
    """
    try:
        from .sql_reference import sql_rule
        return any(receipt==evaluate_control(case,control,receipt["catalog_version"],receipt["catalog_digest"],engine)
                   for engine in (None,sql_rule))
    except (KeyError,TypeError,ValueError,AttributeError,OverflowError):
        return False


def evaluate_case(case, catalog, evaluator=None):
    validate_catalog(catalog)
    digest=seal(catalog)
    return [evaluate_control(case,c,catalog["catalog_version"],digest,evaluator) for c in catalog["controls"]]
