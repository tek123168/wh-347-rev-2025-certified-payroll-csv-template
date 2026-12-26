#!/usr/bin/env python3
"""Zero-dependency sanity checker for weekly WH-347 certified payroll CSVs."""
import csv
import sys

def check(path: str) -> None:
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    total_gross = 0.0
    total_net = 0.0
    for r in rows:
        st_hrs = sum(float(r[k]) for k in ("mon_st", "tue_st", "wed_st", "thu_st", "fri_st"))
        ot_hrs = sum(float(r[k]) for k in ("sat_ot", "sun_ot"))
        base = float(r["base_rate_usd"])
        fringe = float(r["fringe_cash_usd"])
        gross = round(st_hrs * (base + fringe) + ot_hrs * (base * 1.5 + fringe), 2)
        ded = round(sum(float(r[k]) for k in ("fica_usd", "federal_tax_usd", "state_tax_usd", "other_deductions_usd")), 2)
        net = round(gross - ded, 2)
        total_gross += gross
        total_net += net
        print(f"{r['worker_name']:20s} | ST={st_hrs:4.1f}h OT={ot_hrs:4.1f}h | Gross=${gross:8.2f} | Ded=${ded:7.2f} | Net=${net:8.2f}")
    print(f"TOTAL ({len(rows)} workers): Gross=${total_gross:,.2f} | Net=${total_net:,.2f}")

if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "sample_wh347_weekly_payroll.csv")
