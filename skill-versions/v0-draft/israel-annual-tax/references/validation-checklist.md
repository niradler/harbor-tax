# Validation Checklist

## Overview

Validation means independently recalculating every number in the tax report from source documents and comparing. Zero tolerance — any discrepancy must be explained.

## Phase 1 — Document Completeness

```
□ Count 106 forms — one per employer listed in section ב
□ Count 867 forms — one per Israeli broker
□ Foreign broker statement — covers full year (Jan 1 - Dec 31)
□ Pension certificate — matches employer count
□ Insurance certificate — if claiming ביטוח חיים
□ Accountant invoice — if fee deducted from salary
□ Donation receipts — if claiming
□ ESOP documents — if exercised/sold options during year
```

## Phase 2 — Income Validation

### Salary (שדה 158)
```python
# Extract from each 106 form
emp1_salary = 106_form_1.field_158
emp2_salary = 106_form_2.field_158
esop_piruti = esop_106.field_158  # ESOP ordinary income
accountant_fee = invoice_amount   # If applicable

# Calculate
expected_158 = emp1_salary + emp2_salary + esop_piruti - accountant_fee

# Compare
assert report.field_158 == expected_158, f"Salary mismatch: {report.field_158} vs {expected_158}"
```

### Withholding (שדה 042)
```python
# From each 106
emp1_tax = 106_form_1.field_042
emp2_tax = 106_form_2.field_042
esop_tax = esop_106.field_042

# Calculate
expected_042 = emp1_tax + emp2_tax + esop_tax

# Compare
assert report.field_042 == expected_042
```

### Other Aggregated Fields
```python
# Insured income (244)
expected_244 = sum(emp.field_244 for emp in all_106_forms if emp.field_244)
assert report.field_244 == expected_244

# Determining wage (218)
expected_218 = sum(emp.field_218 for emp in all_106_forms if emp.field_218)
assert report.field_218 == expected_218

# Employer pension (248)
expected_248 = sum(emp.field_248 for emp in all_106_forms if emp.field_248)
assert report.field_248 == expected_248

# Employee pension (045)
expected_045 = sum(emp.field_045 for emp in all_106_forms if emp.field_045)
assert report.field_045 == expected_045
```

### Special Income
```python
# From 867 forms
interest_25 = sum(b.interest_25 for b in israeli_brokers)
dividends_25 = sum(b.dividends_25 for b in israeli_brokers)
capital_gains = sum(b.capital_gains for b in israeli_brokers)

# From foreign brokers (converted to NIS)
foreign_gains = sum(b.gains_nis for b in foreign_brokers)
foreign_dividends = sum(b.dividends_nis for b in foreign_brokers)

# ESOP honi
esop_honi = esop_106.honi_amount

# Compare each to report
assert report.interest_securities_25 == interest_25
assert report.dividend_25 == dividends_25
# etc.
```

## Phase 3 — Tax Calculation Validation

### ALWAYS USE CODE — never mental math

```python
# 1. Progressive tax on labor income
BRACKETS = [(84120,.10),(120720,.14),(193800,.20),(269280,.31),(560280,.35),(float('inf'),.47)]

def progressive_tax(income):
    tax, prev = 0, 0
    for top, rate in BRACKETS:
        if income <= prev: break
        tax += (min(income, top) - prev) * rate
        prev = top
    return round(tax)

expected_progressive = progressive_tax(total_salary)
assert report.progressive_tax == expected_progressive

# 2. Special rate taxes
for item in special_items:
    expected_tax = round(item.amount * item.rate)
    assert item.reported_tax == expected_tax

# 3. ESOP honi
expected_esop_tax = round(esop_honi * 0.25)
assert report.esop_honi_tax == expected_esop_tax

# 4. מס יסף
total_income = total_salary + esop_honi + sum(special_amounts)
yesef_taxable = max(0, total_income - YESEF_THRESHOLD)
expected_yesef = round(yesef_taxable * 0.03)
assert report.yesef == expected_yesef

# 5. Gross tax
expected_gross = expected_progressive + sum(special_taxes) + expected_esop_tax + expected_yesef
assert report.gross_tax == expected_gross
```

### Credit Validation
```python
# Credit points
expected_resident_credit = round(credit_points * CREDIT_POINT_VALUE)
assert report.resident_credit == expected_resident_credit

# Life insurance
expected_life_credit = round(life_insurance_premium * 0.25)
assert report.life_insurance_credit == expected_life_credit

# Pension credit — complex, typically taken from accountant
# Verify: pension_credit / 0.35 = qualifying pension amount
qualifying_base = report.pension_credit / 0.35
# This should be a reasonable fraction of total employee pension deposits

# Total credits
expected_total_credits = sum(all_credit_items)
assert report.total_credits == expected_total_credits
```

### Balance Validation
```python
# Tax due
expected_tax_due = expected_gross - expected_total_credits
assert report.tax_due == expected_tax_due

# Total paid
expected_paid = (
    total_withholding_042 +   # salary withholding
    other_withholding_043 +   # broker withholding
    approval_withholding +     # other certificates
    foreign_tax_credit         # foreign tax paid
)
assert report.total_paid == expected_paid

# Balance
expected_balance = expected_tax_due - expected_paid
assert report.balance == expected_balance
```

## Phase 4 — Cross-Document Consistency

### נספח פרוטים vs 1301
```
For each line in נספח פרוטים:
  - Source name should match a 106 form
  - Amount should match the 106 field
  - Sum of all lines per field = 1301 total for that field
```

### השומה הצפויה vs 1301
```
שומה.הכנסה_חייבת = 1301 total taxable income
שומה.מס_ברוטו = calculated gross tax
שומה.זיכויים = calculated total credits
שומה.מס_מגיע = gross - credits
שומה.שולם = 1301.total_paid
שומה.יתרה = due - paid
```

## Common Validation Failures

| Error | Cause | Fix |
|-------|-------|-----|
| Progressive tax is ~₪4K too high | Used 50% instead of 47% for labor | Use 47% max bracket |
| Total salary doesn't match | Forgot ESOP piruti or accountant deduction | Check all 106 sources |
| מס יסף is wrong | Didn't include capital gains in base | Use ALL income |
| Withholding doesn't match | Double-counted foreign tax credit | It goes in payments OR credits, not both |
| Balance is off by small amount | Rounding differences | Accept ±1 ₪ |
| Missing income source | Didn't include a short-term employer | Check employment dates |

## Validation Report Template

```
═══════════════════════════════════════
VALIDATION REPORT — Tax Year [YEAR]
═══════════════════════════════════════

INCOME:
  Salary (158):     Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  Withholding (042): Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  Insured (244):    Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  ...

TAX CALCULATION:
  Progressive:      Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  Special rates:    Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  מס יסף:          Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  Gross tax:        Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]

CREDITS:
  Total:            Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]

BALANCE:
  Tax due:          Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  Paid:             Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]
  Balance:          Calc: ₪XXX,XXX  Report: ₪XXX,XXX  [✅/❌]

RESULT: [ALL PASS / X FAILURES]
═══════════════════════════════════════
```
