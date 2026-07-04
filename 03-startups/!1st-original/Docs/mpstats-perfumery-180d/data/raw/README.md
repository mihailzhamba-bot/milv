# raw/ — MPStats source JSON (archived out of git)

**Archived:** 2026-07-03 · **Reason:** 766MB raw JSON excluded from git repo (clone-friendly) · **Archive:** `~/Desktop/mpstats-raw-2026-06.tar.gz` (28MB)

## To restore

```bash
cd 03-startups/!1st-original/Docs/mpstats-perfumery-180d/
tar -xzf ~/Desktop/mpstats-raw-2026-06.tar.gz
# → data/raw/*.json restored
```

## To regenerate from scratch

Run scripts in order:
1. `02_fetch_brands.py` — top brands by subject (WB Content API + MPStats)
2. `02b_fetch_brands_by_subject.py` — per-subject brand lists
3. `05_fetch_skus.py` — SKU details for selected brands

Requires MPStats API token in `~/.claude/wb-tokens/mpstats.env`. Subscription active until 2026-05-25 + renewed (130/3000 calls used as of 2026-06-30).

## Why archived

15 raw JSON files (46-73MB each) = 766MB total. JSON compresses 27x to 28MB. Keeping raw data in git makes every clone fetch 766MB of regenerable data. DASHBOARD.html, REPORT.md, CSVs, XLSXs (the actual artifacts) stay in git; only source JSON moved out.
