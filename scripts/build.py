"""Build data/wfh-history.csv and data/wfh-monthly.csv from the WFH Research workbook in archive/."""
import csv
from pathlib import Path

import openpyxl

root = Path(__file__).resolve().parent.parent
wb = openpyxl.load_workbook(root / "archive" / "WFHtimeseries_monthly.xlsx", data_only=True)


def sheet(name):
    rows = [r for r in wb[name].iter_rows(values_only=True) if r[0] is not None]
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:]]


def num(v):
    return "" if v in (None, "") else f"{float(v):.2f}"


def month(d):
    return d.strftime("%Y-%m-01")


with open(root / "data" / "wfh-history.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "wfh_share", "source", "full_remote_share", "note"])
    for r in sheet("WFH 1965 - present"):
        w.writerow([month(r["date"]), num(r["WFH_share"]), r["Source_historical_series"] or "",
                    num(r["fullremote_hist"]), (r["Notes"] or "").strip()])

monthly = {}
def add(name, cols):
    for r in sheet(name):
        if r["date"].year < 2020 or (r["date"].year == 2020 and r["date"].month < 5):
            continue
        d = monthly.setdefault(month(r["date"]), {})
        for src, dst in cols.items():
            d[dst] = num(r[src])
        note = (r.get("Notes") or "").strip()
        if note and name == "WFH before-during COVID":
            d["note"] = note

add("WFH before-during COVID", {"wfhcovid_matquestion": "wfh_share"})
add("Workday-weighted WFH series", {"wfhcovid_matquestion_daywt": "wfh_share_workday_weighted"})
add("Full Remote-Hybrid-Full Onsite", {"full_onsite_curr": "full_onsite", "hybrid_curr": "hybrid", "full_remote_curr": "full_remote"})
add("WFH Rates for Women & Men", {"wfhcovid_fracmat_women": "wfh_share_women", "wfhcovid_fracmat_men": "wfh_share_men"})
add("Employer Plans post-COVID WFH", {"wfhcovid_fracmat_hMAd": "actual_days_per_week", "wfh_days_postCOVID_planMAd": "employer_planned_days_per_week"})
add("Worker Desires post-COVID WFH", {"wfh_days_postCOVID_desMAd": "worker_desired_days_per_week"})

cols = ["date", "wfh_share", "wfh_share_workday_weighted", "full_onsite", "hybrid", "full_remote",
        "wfh_share_women", "wfh_share_men", "actual_days_per_week", "employer_planned_days_per_week",
        "worker_desired_days_per_week", "note"]
with open(root / "data" / "wfh-monthly.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(cols)
    for d in sorted(monthly):
        w.writerow([d] + [monthly[d].get(c, "") for c in cols[1:]])
