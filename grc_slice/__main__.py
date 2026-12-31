import argparse, json
from pathlib import Path
from .experiment import inputs,bundle,write,verify,read,run

def main():
    p=argparse.ArgumentParser(description="Offline GRC assurance-to-risk research slice (fictional inputs only)")
    s=p.add_subparsers(dest="cmd",required=True)
    d=s.add_parser("demo");d.add_argument("--out",default="reports/demo-bundle.json");d.add_argument("--cases",nargs="+",help="Export selected fixture IDs; benchmark still requires all cases")
    b=s.add_parser("benchmark");b.add_argument("--out",default="reports/matched-benchmark.json")
    v=s.add_parser("verify");v.add_argument("bundle")
    a=p.parse_args()
    if a.cmd=="verify":
        ok=verify(read(a.bundle));print("Verified deterministic replay" if ok else "Bundle verification FAILED");return 0 if ok else 1
    data=inputs()
    if a.cmd=="demo":
        if a.cases:
            requested=set(a.cases)
            if len(requested)!=len(a.cases) or not requested<={x["id"] for x in data["workload"]}:
                p.error("Unknown or duplicate fixture ID")
            data["workload"]=[x for x in data["workload"] if x["id"] in requested]
            data["expected"]["cases"]=[x for x in data["expected"]["cases"] if x["id"] in requested]
        obj=bundle(data);write(a.out,obj)
        print(f"{len(obj['results'])} fixture cases; {sum(len(x['receipts']) for x in obj['results'])} control receipts; results are synthetic")
        for x in obj["results"]:
            if x["case"] in ("F01","F04","F05","F06","F11"):
                d=x["decision"];print(f"{x['case']} {', '.join(r['result'] for r in x['receipts'])}: {d['recommendation']} | mean annual loss USD {d['current']['mean_annual_loss']:,.2f}")
        return 0
    obj=run(data);write(a.out,obj)
    good=True
    for c in obj["comparators"]:
        if c["score"]:
            r=c["score"]; passed=sum(d["pass"] for d in c["maintenance"])
            print(f"{c['name']}: {r['correct_claims']}/{r['claims']} control states; {r['correct_decisions']}/{r['cases']} decisions; {passed}/{len(c['maintenance'])} change drills")
            good &= r["correct_claims"]==r["claims"] and r["correct_decisions"]==r["cases"] and passed==len(c["maintenance"])
        else: print(f"{c['name']}: NOT RUN")
    return 0 if good and obj["backend_control_disagreements"]==0 else 1
if __name__=="__main__": raise SystemExit(main())
