# Year rules — index

Pick the file for the tax year being filed. Never reuse another year's numbers. `scripts/taxcalc.py` holds the same values in `YEARS`; change both together.

| Year | File | Headline change |
|---|---|---|
| 2023 | `years/2023.md` | CPI-updated brackets; surtax threshold 698,280 |
| 2024 | `years/2024.md` | CPI update; surtax threshold 721,560; credit point 2,904 |
| 2025 | `years/2025.md` | freeze 2025–2027; +2% surtax on capital income alone; VAT 18% |
| 2026 | `years/2026.md` | 20% and 31% brackets widened (228,000 / 301,200) |

## Rules that do not change by year

- Special rates: capital gains and 102 capital track 25% (30% material shareholder); dividends 25%/30%; unlinked shekel deposit interest 15%; securities interest 25%.
- Loss order: foreign losses → foreign gains → foreign dividends/interest; remaining + Israeli losses → all gains; carried-forward losses → gains only; remaining current loss → Israeli dividends/interest ≤25%.
- Foreign tax credit: capped at Israeli tax on foreign income after offsets.
- Accountant / representative fee, VAT included, is deducted from salary income.
