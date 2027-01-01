"""Conservative collection request planner for original synthetic audit requests."""
from copy import deepcopy
from .core import seal
from .experiment import ROOT, write, read

FIELDS = ("owner", "artifact", "scope", "period", "audience", "freshness_hours", "control_ref")

def plan(requests, contract_digest):
    if len({r["id"] for r in requests}) != len(requests):
        raise ValueError("Duplicate requests")
    groups = {}
    for r in requests:
        context = {k:r[k] for k in FIELDS}
        context["contract_digest"] = contract_digest
        eligible = (r.get("mapping_review") == "reviewed" and
                    r.get("reviewed_context") == seal(context))
        # No collection consolidation when the mapping or context is unresolved.
        group = seal(context) if eligible else seal({"unreviewed_request":r["id"]})
        groups.setdefault(group, {"collection_id":group, "context":context,
            "reviewed":eligible, "requests":[]})["requests"].append(r["id"])
    return {"label":"SYNTHETIC collection planning; no evidence acceptance or labor savings measured",
            "source_requests":len(requests),"planned_collections":len(groups),
            "avoided_duplicate_asks":len(requests)-len(groups),
            "groups":sorted(groups.values(),key=lambda g:g["requests"][0])}

def demo():
    contract=read(ROOT/"reports/contract-evaluation.json")["contract_digest"]
    def req(id,profile,owner,artifact,control,scope="ledger-production",period=None,
            audience="audit-team",freshness=48,reviewed=True):
        r={"id":id,"profile":profile,"owner":owner,"artifact":artifact,"control_ref":control,
           "scope":scope,"period":period or ["2026-12-01","2026-12-31"],
           "audience":audience,"freshness_hours":freshness,"mapping_review":"reviewed" if reviewed else "candidate"}
        r["reviewed_context"]=seal(dict({k:r[k] for k in FIELDS},contract_digest=contract)) if reviewed else None
        return r
    rows=[
       req("Q01","PROFILE-A","Identity","privileged owner receipt","AC-001@1"),
       req("Q02","PROFILE-B","Identity","privileged owner receipt","AC-001@1"),
       req("Q03","PROFILE-C","Identity","privileged owner receipt","AC-001@1"),
       req("Q04","PROFILE-A","Change","change approval receipt","CM-001@1"),
       req("Q05","PROFILE-B","Change","change approval receipt","CM-001@1"),
       req("Q06","PROFILE-C","Change","change approval receipt","CM-001@1", audience="restricted-assessor"),
       req("Q07","PROFILE-C","Identity","privileged owner receipt","AC-001@1",period=["2026-11-01","2026-11-30"]),
       req("Q08","PROFILE-A","Identity","privileged owner receipt","AC-001@1",scope="ai-triage-production"),
       req("Q09","PROFILE-B","Identity","privileged owner receipt","AC-001@1",reviewed=False),
       req("Q10","PROFILE-C","Identity","privileged owner receipt","AC-001@1",freshness=24),
    ]
    out=plan(rows,contract)
    altered=deepcopy(rows);altered[1]["audience"]="restricted-assessor"
    out.update({"requests":rows,"contract_digest":contract,
                "changed_audience_collections":plan(altered,contract)["planned_collections"],
                "changed_contract_collections":plan(rows,"new-contract")["planned_collections"]})
    return out

if __name__=="__main__":
    r=demo();write(ROOT/"reports/request-reuse.json",r)
    print(f"{r['source_requests']} requests -> {r['planned_collections']} collections (synthetic)")
