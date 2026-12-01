# Year rules

`scripts/taxcalc.py` holds the same numbers in `YEARS`. Change both together.

## Brackets — labor income (annual ILS)

| Rate | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| 10% | ≤ 81,480 | ≤ 84,120 | ≤ 84,120 | not modelled yet — verify |
| 14% | ≤ 116,760 | ≤ 120,720 | ≤ 120,720 | |
| 20% | ≤ 187,440 | ≤ 193,800 | ≤ 193,800 | |
| 31% | ≤ 260,520 | ≤ 269,280 | ≤ 269,280 | |
| 35% | ≤ 542,160 | ≤ 560,280 | ≤ 560,280 | |
| 47% | above | above | above | |

2025–2027: brackets, credit points and ceilings are frozen (no CPI update) by the 2025 Arrangements Law.

## Surtax (מס יסף, סעיף 121ב)

| Year | Threshold | Rule |
|---|---|---|
| 2023 | 698,280 | 3% on total taxable income above the threshold |
| 2024 | 721,560 | 3% on total taxable income above the threshold |
| 2025+ | 721,560 | 3% as above **plus 2% on the part of capital income (הכנסה ממקורות הוניים) alone above the threshold** |

The 2% test looks at capital income by itself, not at total income. Labor income above the ceiling with capital income below it → 3% only. Section 102 capital-track gains count as capital income. Source: Tax Authority instruction 5/2025.

Effective top rates 2025: labor 47% + 3% = 50%; capital gains 25% + 3% + 2% = 30%.

## Special rates

| Income | Rate |
|---|---|
| Capital gains on securities (Israeli and foreign), 102 capital track | 25% (30% for a material shareholder) |
| Dividends | 25% (30% material shareholder) |
| Unlinked shekel deposit interest | 15% |
| Interest on securities / linked | 25% |

## Credits

| Item | 2023 | 2024 | 2025 |
|---|---|---|---|
| Credit point (annual) | 2,820 | 2,904 | 2,904 |
| Pension 45א: 35% of employee deposits up to 7% of insured income capped at | 112,800 | 116,400 | 116,400 |
| Life insurance | 25% of premiums | 25% | 25% |
| Donations sec. 46 | 35%, min 200 | 35%, min 207 | 35%, min 207 |

## Validation

The 2023, 2024 and 2025 parameters reproduce three real filed assessments to within ₪2 (`python3 scripts/taxcalc.py --self-check`).
