#!/usr/bin/env python3
"""Validate the research corpus and generate human/machine-readable summaries.
No internet, cloud, credentials, or third-party packages needed."""
import argparse
import csv
import io
import json
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIMENSIONS = ("technical", "market", "novelty", "education", "expansion", "priority")
DISPOSITIONS = {"Foundation", "Shortlist", "Consolidate", "Reuse"}
LEVELS = {"Entry", "Entry–Mid", "Mid", "Mid–Senior", "Senior"}
STATUSES = {"employer/ATS", "mirror", "community-only"}

def load():
    return (json.loads((ROOT / "data/projects.json").read_text()),
            json.loads((ROOT / "data/modules.json").read_text()))

def validate(projects, modules):
    ids = [m["id"] for m in modules]
    assert len(ids) == len(set(ids)), "duplicate modules"
    assert len(projects) == 30, "expected 30 assignments"
    for n, p in enumerate(projects, 1):
        assert p["id"] == f"GHM-{n:02d}", "missing or unordered ID"
        assert p["date"] == (date(2026,12,1)+timedelta(days=n)).isoformat()
        assert p["level"] in LEVELS
        assert p["disposition"] in DISPOSITIONS
        assert set(p["scores"]) == set(DIMENSIONS)
        assert all(type(v) is int and 1 <= v <= 5 for v in p["scores"].values())
        assert p["modules"] and set(p["modules"]) <= set(ids)
        assert len(p["modules"]) == len(set(p["modules"]))
        assert len(p["tags"]) == len(set(p["tags"]))
        for field in ("title","employer","role","assignment_requirement","deliverable",
                      "stack","critique","elevation","category","original_loe"):
            assert isinstance(p[field],str) and p[field].strip(), (p["id"],field)
        assert p["verification"]["status"] in STATUSES
        if p["verification"]["status"] == "community-only":
            assert p["verification"]["url"] is None and p["original_url"] is None
        else:
            assert p["verification"]["url"].startswith("https://")
            assert p["original_url"].startswith("https://")
        if p["secondary"]:
            assert p["secondary"]["verification_url"].startswith("https://")
    assert set(m["layer"] for m in modules) == {"core","domain"}

def compute(projects, modules):
    primary = Counter(p["employer"] for p in projects)
    mentions = Counter()
    role_keys, all_employers = set(), set()
    all_leads = 0
    for p in projects:
        occurrences = [(p["employer"],p["role"],p["original_url"])]
        if p["secondary"]:
            s=p["secondary"]
            occurrences.append((s["employer"],s["role"],s["original_url"]))
        mentions.update(sorted(set(e for e,_,_ in occurrences)))
        for e,r,u in occurrences:
            all_employers.add(e)
            role_keys.add((e,u or r))
            all_leads += 1
    categories = Counter(p["category"] for p in projects)
    module_counts = Counter(m for p in projects for m in p["modules"])
    level_counts = Counter(p["level"] for p in projects)
    tag_counts = Counter(t for p in projects for t in p["tags"])
    statuses = Counter(p["verification"]["status"] for p in projects)
    decisions = Counter(p["disposition"] for p in projects)
    # Broad control/evidence category combination chosen in methodology.
    control_core = sum(categories[x] for x in ("Control design and framework alignment",
                                              "Controls and technical assurance","Evidence and audit operations"))
    # Parsing the assignment's original weekend estimate; not staff-days.
    lo, hi = 0, 0
    for p in projects:
        raw=p["original_loe"].split(" ")[0].split("–")
        lo += int(raw[0]); hi += int(raw[-1])
    by_priority = {str(k):[p["id"] for p in projects if p["scores"]["priority"]==k]
                   for k in range(1,6)}
    return {"assignments":len(projects),"role_mentions":all_leads,
            "distinct_role_leads":len(role_keys),"primary_employers":len(primary),
            "all_employers":len(all_employers),"primary_employer_counts":dict(primary.most_common()),
            "employer_mention_counts":dict(mentions.most_common()),
            "category_counts":dict(categories.most_common()),"level_counts":dict(level_counts.most_common()),
            "module_counts":dict(module_counts.most_common()),"tag_counts":dict(tag_counts.most_common()),
            "source_status_counts":dict(statuses.most_common()),"disposition_counts":dict(decisions.most_common()),
            "control_evidence_focus":control_core,"assignment_weekends_additive_min":lo,
            "assignment_weekends_additive_max":hi,"priority_groups":by_priority,
            "module_trace":{m["id"]:[p["id"] for p in projects if m["id"] in p["modules"]] for m in modules}}

def mk_summary(s):
    lines=["# Computed snapshot", "", "Generated from data/projects.json and data/modules.json by scripts/analyze.py. Counts are descriptive of the curated corpus, not estimates of the labor market.", "",
           f"- {s['assignments']} assignments; {s['role_mentions']} role mentions; {s['distinct_role_leads']} distinct role leads.",
           f"- {s['primary_employers']} distinct primary employers; {s['all_employers']} employers including alternatives.",
           f"- {s['control_evidence_focus']}/{s['assignments']} primary control/evidence/monitoring focus.",
           f"- Nominal sequential effort: {s['assignment_weekends_additive_min']}–{s['assignment_weekends_additive_max']} weekends (assignment estimates added, excludes waiting/parallelism/overlap; not a delivery estimate).",""]
    for name,key in (("Primary focus","category_counts"),("Primary employer","primary_employer_counts"),
                     ("Employer mentions including alternate roles","employer_mention_counts"),
                     ("Assignment level","level_counts"),("Cross-cutting tags (non-exclusive)","tag_counts"),
                     ("Primary posting evidence tier","source_status_counts"),("Module mapping (non-exclusive)","module_counts"),
                     ("Disposition","disposition_counts")):
        lines.extend([f"## {name}","","| Label | Count |","|---|---:|"])
        lines.extend(f"| {k} | {v} |" for k,v in s[key].items())
        lines.append("")
    lines += ["## Module traceability","","| Module | Assignments |","|---|---|"]
    lines += [f"| {k} | {', '.join(v)} |" for k,v in s["module_trace"].items()]
    lines += ["","## Priorities","","| Score | IDs |","|---|---|"]
    lines += [f"| {k} | {', '.join(v)} |" for k,v in s["priority_groups"].items()]
    return "\n".join(lines)+"\n"

def mk_catalog(projects):
    lines=["# Assignment-level research register", "",
           "Thirty independent paraphrases of the GRC Engineering Club December 2026 exercise series; job leads and analyst judgments are separated. For scoring definitions, see [methodology](methodology.md). Portfolio references are potential reuse, not deliverable-completion claims.", ""]
    for p in projects:
        v=p["verification"]; sec=p["secondary"]
        lines += [f"## {p['id']} — {p['title']}","",
                  f"**{p['date']} · {p['employer']} — {p['role']}**  ",
                  f"Level: {p['level']} · Original LOE: {p['original_loe']} · Disposition: {p['disposition']}.  ",
                  f"Primary focus: {p['category']}.",
                  ""]
        if p["original_url"]: lines += [f"- [Original job lead]({p['original_url']})"]
        if v["url"]: lines += [f"- Evidence ({v['status']}): [retrieved job listing]({v['url']}). {v['note']}"]
        else: lines += [f"- Evidence ({v['status']}): {v['note']}"]
        if sec: lines += [f"- Alternative: {sec['employer']} — {sec['role']}. [Original]({sec['original_url']}); [retrieved]({sec['verification_url']}) ({sec['status']})."]
        lines += ["",f"**Assignment asks:** {p['assignment_requirement']}",
                  f"**Deliverables:** {p['deliverable']}",
                  f"**Suggested stack:** {p['stack']}",
                  f"**Methodological gap:** {p['critique']}",
                  f"**Practitioner-grade elevation:** {p['elevation']}",
                  f"**Reusable modules:** {', '.join(p['modules'])}.",
                  "**Existing portfolio candidates:** "+", ".join(f"[{x.split('/')[-1]}]({x})" for x in p["portfolio_candidates"])+".",
                  "**Scores (1–5):** "+", ".join(f"{k} {p['scores'][k]}" for k in DIMENSIONS)+".",""]
    return "\n\n".join(lines)+"\n"

def mk_csv(projects):
    buf=io.StringIO(newline="")
    columns=["id","date","title","employer","role","level","original_loe","category",
             "disposition","modules","tags",*DIMENSIONS,"original_url","source_status",
             "source_url","secondary_employer","secondary_role","secondary_url","assignment_requirement",
             "deliverable","critique","elevation","portfolio_candidates"]
    w=csv.DictWriter(buf, fieldnames=columns, lineterminator="\n")
    w.writeheader()
    for p in projects:
        s=p["secondary"] or {}
        row={k:p.get(k,"") for k in columns}
        row.update(p["scores"])
        for k in ("modules","tags","portfolio_candidates"): row[k]="; ".join(p[k])
        row.update(source_status=p["verification"]["status"],source_url=p["verification"]["url"],
                   secondary_employer=s.get("employer",""),secondary_role=s.get("role",""),
                   secondary_url=s.get("verification_url",""))
        w.writerow(row)
    return buf.getvalue()

def outputs(projects,modules):
    summary=compute(projects,modules)
    return {
        "data/summary.json":json.dumps(summary,indent=2,ensure_ascii=False)+"\n",
        "data/projects.csv":mk_csv(projects),
        "docs/computed-summary.md":mk_summary(summary),
        "docs/assignment-register.md":mk_catalog(projects)
    }

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true",help="fail if generated artifacts are stale")
    args=parser.parse_args()
    p,m=load(); validate(p,m)
    for name,body in outputs(p,m).items():
        path=ROOT/name
        if args.check:
            assert path.read_text()==body, f"{name} is stale: run python scripts/analyze.py"
        else:
            path.write_text(body)
    print("Validated 30 assignments and generated artifacts.")
