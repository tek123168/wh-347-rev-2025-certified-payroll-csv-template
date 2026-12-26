# Rev. Jan 2025 Form WH-347 Certified Payroll CSV Template

Free, open-source CSV starter template and prevailing-wage validation reference for US Department of Labor Form WH-347 (Rev. Jan 2025, OMB 1235-0008).

Need a printable Rev. Jan 2025 WH-347 PDF, LCPtracker CSV, or California DIR eCPR XML V2 directly from your Gusto, QuickBooks Online, or ADP RUN payroll CSV?
Try the free browser builder: **[CertifiedPayrollDocs.com](https://certifiedpayrolldocs.com/?utm_source=github&utm_medium=readme&utm_campaign=wh347_template)** (first 2 weekly WH-347 PDFs free, no card required).

## What Is Included
- `sample_wh347_weekly_payroll.csv` - Clean Gusto/QuickBooks-compatible weekly crew export covering straight-time, overtime (1.5x), cash-in-lieu fringe rates, and standard deductions.
- `wh347_rev2025_columns.md` - Quick field mapping for Rev. Jan 2025 updates (Columns 1A-1E, 6B/6C fringe split, and Statement of Compliance fields).
- `verify_wh347_math.py` - Zero-dependency Python script that validates weekly hours, overtime minimums, and gross-to-net payroll tie-out before filing.

## Quick Verification
```bash
python3 verify_wh347_math.py sample_wh347_weekly_payroll.csv
```

*Disclaimer: Independent educational and formatting template. Not affiliated with or endorsed by the US Department of Labor.*
