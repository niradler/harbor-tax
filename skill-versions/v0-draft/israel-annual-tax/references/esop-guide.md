# ESOP / Stock Options — Israeli Tax Guide (Section 102)

## Overview

Israeli employees receiving stock options or RSUs from their employer typically have them held in a **section 102 trust**. The tax treatment depends on the track (מסלול) and timing.

## Section 102 Tracks

### מסלול הוני (Capital Gains Track)
- **Most common** for Israeli tech employees
- Employer does NOT deduct the benefit as expense
- Gain taxed at **25% capital gains** rate
- Requires minimum **2-year trust period** from grant date
- If sold AFTER trust period → all gain is הוני (25%)
- If sold BEFORE trust period → all gain becomes פירותי (up to 47%)

### מסלול פירותי (Ordinary Income Track)
- Employer deducts the benefit as salary expense
- Employee taxed at **progressive rates** (up to 47%)
- No minimum holding period required
- Less common — usually employer's choice

### Mixed Situation
When a 106 from ESOP shows BOTH פירותי and הוני:
- **Different lots** may have been on different tracks
- **Or** part of the gain is attributable to pre-grant appreciation (פירותי) and post-grant is הוני
- The trustee calculates the split

## Reading an ESOP 106

| Field | Meaning |
|-------|---------|
| ני״ע ס׳102 הכנסת עבודה [172,158] | **פירותי** — taxed as salary |
| ני״ע ס׳102 מסלול הוני | **הוני** — taxed as 25% capital gains |
| סה״כ | Total ESOP benefit |
| מס הכנסה [042] | Tax withheld by trustee |
| ביטוח לאומי | National insurance on piruti portion only |
| שכר חייב ב.ל. | NI base — usually = piruti only |

## How ESOP Goes Into 1301

```
ESOP פירותי → ADD to field 158 (salary total)
              → progressive tax brackets apply (up to 47%)
              → contributes to מס יסף base

ESOP הוני →   Goes to נספח ג׳ (capital gains appendix)
              → flat 25% tax rate
              → contributes to מס יסף base

ESOP tax withheld → ADD to field 042 (withholding total)
```

## Why ESOP Often Over-Withholds

The ESOP trustee withholds tax conservatively because:
1. They don't know your total income from other employers
2. They apply maximum rates to be safe
3. The הוני portion gets exactly 25% — that's correct
4. The פירותי portion gets withheld at ~50% (assuming max bracket)

But: if your total salary (without ESOP) is below the 47% threshold, the effective rate on ESOP piruti should be lower → potential refund.

However: מס יסף (3%) applies to ALL income above threshold, and the trustee may or may not include it → potential underpayment.

## Calculating ESOP Tax

```python
# Correct calculation
esop_piruti = 106.field_158  # e.g., 85,000
esop_honi = 106.honi_field   # e.g., 140,000

# Piruti is part of total salary → progressive tax
total_salary = other_employers + esop_piruti - accountant_fee
progressive_tax = calc_brackets(total_salary)  # includes ESOP piruti

# Honi is flat 25%
honi_tax = round(esop_honi * 0.25)

# Both contribute to מס יסף base
total_for_yesef = total_salary + esop_honi + other_special_income
yesef = round(max(0, total_for_yesef - threshold) * 0.03)
```

## RSU vs Options

### RSUs (Restricted Stock Units)
- No exercise price — full value is the benefit
- At vesting: shares deposited in trust
- At sale: gain = sale_price - 0 (or vesting price depending on track)
- Piruti = typically the full vesting value
- Honi = gain from vesting to sale (if trust period completed)

### Stock Options
- Have an exercise price
- At exercise: shares deposited in trust (employee pays exercise price)
- At sale: gain = sale_price - exercise_price
- Split between piruti and honi depends on track and timing

## ESOP Tax Optimization

1. **Time exercises**: If possible, exercise in a year with lower other income
2. **Spread across years**: Don't exercise everything in one year — מס יסף kills you
3. **Wait for trust period**: Selling before 2 years converts הוני to פירותי (47% vs 25%)
4. **Consider market conditions**: Tax timing vs investment timing trade-off
5. **Coordinate with job change**: If leaving employer, understand the exercise window

## Common ESOP Issues in Tax Reports

| Issue | Impact | Solution |
|-------|--------|----------|
| ESOP piruti not added to salary | Understated income | Must include in field 158 |
| ESOP withholding counted twice | Overstated payments | Only count once in 042 |
| מס יסף on ESOP not calculated | Understated tax | Include ESOP in yesef base |
| Wrong track applied | Wrong tax rate | Verify with trustee 106 |
| Multiple exercises in one year | Higher bracket + more yesef | Consider spreading |
