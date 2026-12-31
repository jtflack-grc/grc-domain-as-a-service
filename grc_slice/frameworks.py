"""Original illustrative obligation profiles, not official framework mappings."""
import argparse
import csv
from collections import Counter
from pathlib import Path

from .experiment import ROOT, inputs, assess, read, write
from .core import seal


def evaluate(case, receipts, profiles):
    rows = []
    for claim in profiles["claims"]:
        candidates = [r for r in receipts if r["control_id"] == claim["control"]]
        receipt = candidates[0] if len(candidates) == 1 else None
        period = ([case["period_start"], case["period_end"]]
                  if claim["period"] == "case" else claim["period"])
        status, reason, receipt_id = "NOT_ASSESSED", "No mapped control", None
        if claim["mapping"] == "partial":
            status, reason = "PARTIAL_NOT_ASSESSED", "Control does not cover the full obligation"
        elif claim["mapping"] == "exact":
            if not receipt:
                status, reason = "UNKNOWN", "No unique control receipt"
            elif (receipt["case_id"] != case["id"] or
                  receipt["control_version"] != claim["version"] or
                  receipt["scope"] != claim["scope"] or
                  [receipt["period_start"], receipt["period_end"]] != period):
                status, reason = "UNKNOWN", "Case, control version, scope or period mismatch"
            else:
                status, reason, receipt_id = receipt["result"], receipt["reason"], receipt["receipt_id"]
        elif claim["mapping"] != "none":
            raise ValueError("Unsupported mapping kind")
        rows.append({"claim_id": claim["id"], "profile": claim["profile"],
                     "mapping": claim["mapping"], "control_id": claim["control"],
                     "scope": claim["scope"], "period": period, "status": status,
                     "reason": reason, "eligible_receipt": receipt_id,
                     "candidate_receipt": receipt["receipt_id"] if receipt else None,
                     "candidate_result": receipt["result"] if receipt else None})
    eligible = [r["eligible_receipt"] for r in rows if r["eligible_receipt"]]
    return {"case": case["id"], "claims": rows,
            "status_counts": dict(Counter(r["status"] for r in rows)),
            "eligible_claims": len(eligible), "unique_eligible_receipts": len(set(eligible)),
            "reusable_claim_links": len(eligible) - len(set(eligible))}


def report(data, profiles):
    return {"label": profiles["label"], "profile_digest": seal(profiles),
            "dataset_digest": seal(data), "eramba_status": "NOT_RUN",
            "cases": [evaluate(case, assess(case, data["catalog"], data["model"])["receipts"], profiles)
                      for case in data["workload"]]}


def export_packages(profiles, directory):
    """Seven-position draft CSVs. Confirm the live import template before use."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for profile in profiles["profiles"]:
        with (directory / (profile["id"] + ".csv")).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\r\n")
            writer.writerow(["chapter_id","chapter_name","chapter_description","item_id",
                             "item_name","item_description","questions"])
            for c in profiles["claims"]:
                if c["profile"] == profile["id"]:
                    writer.writerow([profile["id"], profile["title"], "Original fixture; not official standard",
                                     c["id"], c["title"], c["statement"], "N/A"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="reports/framework-proxies.json")
    parser.add_argument("--packages", default="benchmark/eramba/packages")
    args = parser.parse_args()
    profiles = read(ROOT / "fixtures/framework_profiles.json")
    result = report(inputs(), profiles)
    write(args.out, result)
    export_packages(profiles, args.packages)
    row = result["cases"][0]
    print(f"{len(result['cases'])} cases × {len(row['claims'])} original proxy claims; "
          f"baseline {row['eligible_claims']} eligible claims link to {row['unique_eligible_receipts']} receipts. Eramba NOT RUN.")


if __name__ == "__main__":
    main()
