"""Measure machine time only: not reviewer time, deployment, or SaaS latency."""
import argparse, json, pathlib, platform, sqlite3, statistics, subprocess, sys, time

ROOT=pathlib.Path(__file__).resolve().parents[1]
def measure(backend, task, repeats):
    code=("from grc_slice.experiment import inputs,bundle,verify,maintenance,write,read;"
          "from tempfile import TemporaryDirectory;from pathlib import Path;"
          "d=inputs();")
    if task=="bundle_replay":
        code+=f"b=bundle(d,{backend!r});t=TemporaryDirectory();p=Path(t.name)/'packet.json';write(p,b);assert verify(read(p));t.cleanup()"
    else: code+=f"assert all(x['pass'] for x in maintenance(d,{backend!r}))"
    values=[]
    for _ in range(repeats):
        start=time.perf_counter()
        subprocess.run([sys.executable,"-c",code],cwd=ROOT,check=True,capture_output=True)
        values.append(round(time.perf_counter()-start,4))
    return {"backend":backend,"task":task,"runs_seconds":values,"median_seconds":round(statistics.median(values),4)}
def main():
    p=argparse.ArgumentParser();p.add_argument("--repeats",type=int,default=5);p.add_argument("--out",default="reports/runtime-observations.json")
    args=p.parse_args()
    if not 1<=args.repeats<=20:raise SystemExit("repeats must be 1–20")
    rows=[measure(b,t,args.repeats) for t in ("bundle_replay","maintenance_batch") for b in ("python","sqlite")]
    obj={"method":"Sequential fresh Python subprocess wall time: process startup, deterministic input, 20-case batch, local disk round-trip and replay or five change drills. No warm subprocess reused. No human labor or remote APIs.",
         "python":platform.python_version(),"sqlite":sqlite3.sqlite_version,"os":platform.system(),"repeats":args.repeats,"observations":rows,
         "limitations":"Single shared execution environment; variable load/cache, tiny synthetic workload, no deployment or product data. Does not compare GRC vendor performance."}
    dest=ROOT/args.out;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(obj,indent=2)+"\n")
    print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
