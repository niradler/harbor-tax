# Foreign Income — Israeli Tax Guide (נספח ד׳)

## Overview

Israeli tax residents must report worldwide income. Foreign investment income (from IB, eToro, Schwab, etc.) requires:
1. Converting all amounts to NIS
2. Reporting on נספח ד׳
3. Claiming foreign tax credit (זיכוי מס זר)

## Currency Conversion Rules

### Exchange Rate
- Use **שער יציג** (representative rate) published by Bank of Israel
- Rate on the **transaction date** (not year-end)
- For dividends: rate on **payment date**
- For capital gains: rate on **sale date** for proceeds, rate on **purchase date** for cost basis
- Source: https://www.boi.org.il/en/economic-roles/financial-markets/exchange-rates/

### Inflationary Adjustment (פטור אינפלציוני)
- For assets held > 1 year: cost basis adjusted for Israeli CPI inflation
- Inflationary gain is **exempt** from tax
- Real gain = Total gain - Inflationary gain
- Only the real gain is taxed at 25%

## What to Report from Foreign Broker

### Interactive Brokers — Key Sections of Activity Statement

| Statement Section | What to Extract | Tax Treatment |
|-------------------|----------------|---------------|
| Realized & Unrealized P&L | Realized gains/losses per symbol | 25% on net gain (in NIS) |
| Dividends | Gross dividends received | 25% tax |
| Withholding Tax | US tax withheld on dividends | זיכוי מס זר |
| Interest | Interest earned | 15% or 25% depending on source |
| Commissions | Trading commissions | Deductible from capital gains |
| Forex P&L | Currency gains/losses | Taxable at 25% |
| Deposits/Withdrawals | Cash movements | Not taxable (but track for הצהרת הון) |

### Conversion Example
```
Sold 10 AAPL shares on July 15, 2025:
  Sale proceeds: $1,800
  שער יציג July 15: 3.52
  Proceeds in NIS: 1,800 × 3.52 = ₪6,336

  Cost basis: $1,200 (purchased March 10, 2024)
  שער יציג March 10, 2024: 3.65
  Cost in NIS: 1,200 × 3.65 = ₪4,380

  Gross gain: ₪6,336 - ₪4,380 = ₪1,956
  
  Inflationary adjustment (if held > 1 year):
  CPI March 2024: 106.2
  CPI July 2025: 108.1
  Inflation rate: (108.1/106.2 - 1) = 1.789%
  Inflationary gain: ₪4,380 × 1.789% = ₪78
  
  Real gain: ₪1,956 - ₪78 = ₪1,878
  Tax: ₪1,878 × 25% = ₪470
```

## Foreign Tax Credit (זיכוי מס זר)

### US Dividends — Treaty Rate
- US withholds 15% on dividends (25% if no W-8BEN filed)
- Israel taxes dividends at 25%
- Credit: 15% paid to US → you owe only 10% to Israel
- **Must have W-8BEN on file** with broker to get 15% rate

### Calculation
```
Foreign tax credit = MIN(
  foreign_tax_actually_paid,
  israeli_tax_on_same_income
)

Example:
  Dividends from US stocks: ₪5,000
  US tax withheld (15%): ₪750
  Israeli tax rate (25%): ₪1,250
  Credit: MIN(750, 1,250) = ₪750
  Net Israeli tax: ₪1,250 - ₪750 = ₪500
```

### Important Rules
1. Credit is per-country, per-income-type (basket system)
2. Cannot credit more than Israeli tax on the same income
3. Excess credit can carry forward (up to 5 years)
4. Must provide documentation (1042-S, broker statement)

## נספח ד׳ Structure

### Section 1 — Income by Country
| Column | Content |
|--------|---------|
| מדינה | Country code (US = 001) |
| סוג הכנסה | Income type (dividend, interest, capital gain) |
| סכום בש״ח | Amount in NIS |
| שיעור מס | Tax rate in Israel |
| מס ישראלי | Israeli tax on this income |
| מס זר ששולם | Foreign tax paid |
| זיכוי מותר | Allowed credit (min of Israeli vs foreign) |

### Section 2 — Capital Gains Detail
Each sale transaction with:
- Symbol / description
- Purchase date and cost (NIS)
- Sale date and proceeds (NIS)
- Inflationary adjustment
- Real gain/loss
- Tax rate

## Common Issues

| Issue | Impact | Solution |
|-------|--------|----------|
| No W-8BEN → 30% US withholding | Lose 5% to excess US tax | File W-8BEN immediately |
| Wrong exchange rate | Wrong gain amount | Use שער יציג on trade date |
| Forgot forex gains | Unreported income | Include currency P&L |
| Israeli losses not offset foreign gains | Overpay tax | Losses from any source offset gains from any source |
| Didn't claim foreign tax credit | Double taxation | Always claim זיכוי מס זר |
| Used year-end rate for all trades | Inaccurate conversion | Must use per-trade rate |

## Israeli Broker vs Foreign Broker

| Aspect | Israeli (867) | Foreign (IB/eToro) |
|--------|--------------|-------------------|
| Reporting | Automatic via 867 | Manual calculation |
| Currency | Already in NIS | Must convert |
| Tax withholding | Usually at source | Usually NOT (except US dividends) |
| Inflationary adj | Broker calculates | You calculate |
| Report location | נספח ג׳ | נספח ד׳ |
| Loss offset | Automatic within broker | Must manually offset cross-broker |
