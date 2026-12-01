---
name: israel-annual-tax
description: Complete guide for preparing, calculating, and validating Israeli annual tax reports (דוח שנתי - טופס 1301) for salaried individuals. Use this skill whenever the user mentions Israeli tax return, דוח שנתי, טופס 1301, מס הכנסה שנתי, annual tax filing Israel, tax refund Israel, or wants help collecting documents for tax filing, calculating Israeli income tax, understanding tax brackets/מדרגות מס, validating a tax report against source documents, understanding ESOP/stock option taxation in Israel (section 102), handling foreign broker income (IB, eToro) for Israeli tax, or preparing appendices (נספח ג׳, נספח ד׳, 867). Also trigger when user uploads Israeli tax documents (106 forms, 867 forms, שומה צפויה) or asks about מס יסף, נקודות זיכוי, or any Israeli tax planning question.
---

# Israeli Annual Tax Report — Complete Skill

## Overview

This skill covers the full lifecycle of Israeli annual tax reporting for salaried individuals (שכירים):
1. **Document collection** — what to gather, from where, by when
2. **Data extraction** — reading 106, 867, broker statements
3. **Tax calculation** — progressive rates, special rates, מס יסף, credits
4. **Form filling** — field-by-field 1301 guide
5. **Validation** — cross-checking calculations against source documents
6. **Optimization** — legal tax reduction strategies

## Quick Reference

### Tax Brackets (יגיעה אישית — labor income)

Read `references/tax-tables.md` for full bracket tables for 2024-2026.

**Key rule**: Labor income (משכורת, ESOP פירותי) tops at **47%**. The 50% rate applies ONLY to passive income above the threshold. This is the most common calculation mistake.

### Critical Dates
| Deadline | What |
|----------|------|
| March | Employers issue טופס 106 |
| March-April | Brokers issue טופס 867 |
| May 31 | Filing deadline (without representative) |
| Nov 30 | Filing deadline (with רו״ח representative) |

## Step 1 — Document Collection

Read `references/documents.md` for the complete document checklist with field mappings.

**Minimum required documents:**
- טופס 106 from every employer (including ESOP trustee)
- טופס 867 from every Israeli broker
- Annual statement from foreign brokers
- Pension/insurance certificates (הפניקס, מגדל, הראל etc.)
- Accountant invoice (if applicable)
- Donation receipts (if applicable)

## Step 2 — Data Extraction

### From טופס 106 (employer)
Read `references/form-106-fields.md` for complete field mapping.

**Critical fields to extract:**
| Field | Name | Maps to 1301 |
|-------|------|---------------|
| 172/158 | משכורת | שדה 158 |
| 042 | מס הכנסה שנוכה | שדה 042 |
| 219/218 | משכורת קובעת לקה״ש | שדה 218 |
| 245/244 | הכנסה מבוטחת | שדה 244 |
| 249/248 | הפקדות מעביד לקצבה | שדה 248 |
| 086/045 | קצבה שכיר (ניכוי עובד) | שדה 045 |
| 036/081 | ביטוח חיים | שדה 036 |
| 012/011 | הפחתת הבראה | reference only |

**Aggregation rule**: When multiple employers exist, SUM all matching fields across all 106 forms. Subtract accountant fee from total salary.

### From ESOP/Trustee 106
Read `references/esop-guide.md` for section 102 taxation details.

**Key fields:**
| Field | Name | Treatment |
|-------|------|-----------|
| 172/158 | ני״ע ס׳102 פירותי | Add to salary (progressive tax) |
| — | ני״ע ס׳102 הוני | Capital gains at 25% |
| 042 | מס שנוכה | Add to withholding total |

### From טופס 867 (Israeli broker)
| Item | Tax Rate | 1301 Section |
|------|----------|--------------|
| ריבית על ני״ע | 15% or 25% | שדה 157/060 |
| דיבידנד | 25% (or 30% בעל מניות מהותי) | שדה 141 |
| רווח הון | 25% | נספח ג׳ |

### From Foreign Broker (IB, eToro, Schwab)
Read `references/foreign-income.md` for conversion rules and נספח ד׳.

**Critical rules:**
1. Convert ALL amounts to NIS at the **representative rate (שער יציג) on transaction date**
2. Capital gains = sale proceeds (NIS) - cost basis (NIS) - inflationary adjustment
3. Foreign tax withheld (e.g., US 15% on dividends) → זיכוי מס חו״ל
4. Report on נספח ד׳
5. Israeli broker losses can offset foreign broker gains (and vice versa)

## Step 3 — Tax Calculation

Read `references/tax-tables.md` for bracket tables and `references/calculation-engine.md` for the full algorithm.

### Calculation Order
```
1. Total salary = Σ(all 106 field 158) + Σ(ESOP piruti) - accountant fee
2. Progressive tax = apply brackets to total salary (max 47% for labor)
3. ESOP honi tax = honi amount × 25%
4. Special income tax = each item × its specific rate
5. מס יסף = max(0, total_all_income - threshold) × 3%
6. Gross tax = progressive + ESOP honi + special + yesef
7. Credits = Σ(all credit items)
8. Tax due = gross tax - credits
9. Payments = Σ(all withholding + foreign tax paid)
10. Balance = tax due - payments
```

### מס יסף (High Income Surcharge)
- **Trigger**: Total income (ALL sources) exceeds threshold
- **Rate**: 3% on the excess
- **Key insight**: Almost NEVER withheld at source because no single employer knows total income
- **This is the #1 reason employees with multiple income sources owe tax**

### Credit Points (נקודות זיכוי)
| Status | Points |
|--------|--------|
| תושב ישראל | 2.25 |
| אישה | +0.5 |
| ילד 0-5 | +1.5 (per child) |
| ילד 6-17 | +1.0 (per child) |
| עולה חדש | +3 (declining over years) |
| חייל משוחרר | varies |

Credit value = points × annual credit point value (see tax-tables.md)

## Step 4 — Form 1301 Field Guide

Read `references/form-1301-fields.md` for the complete field-by-field guide.

### Form Structure
| Section | Content | When to fill |
|---------|---------|--------------|
| א | Personal details | Always |
| ב | Personal details cont. | Always |
| ג | Labor income (שדות 158-167) | If have salary |
| ד | Regular-rate income (שדות 170-220) | If have rental/other |
| ה | Special-rate income (שדות 150-340) | If have investments |
| ו | Financial institution | Rarely |
| ז | Additional details + carryforward | If losses/special |
| ח | Capital gains (שדות 054-056) | If sold assets |
| ט | Foreign income (שדה 020) | If foreign income |
| י | Exempt income (שדות 041-046) | If exempt income |
| יא | Additional details | Various |
| יב | Deductions (שדות 049-059) | pension/insurance |
| יג | Credit points (שדות 061-072) | Always |
| יד | Personal credits (שדות 073-089) | insurance/pension |
| טו | Withholding (שדות 083-089) | Always |

## Step 5 — Validation

Read `references/validation-checklist.md` for the complete validation process.

### Cross-Check Matrix
```
For each employer:
  106.field_158 must appear in נספח פרוטים under that employer
  106.field_042 must appear in נספח פרוטים under גביה
  
Aggregates:
  Σ(106.158) - accountant_fee = 1301.field_158
  Σ(106.042) = 1301.field_042 (part of total withholding)
  Σ(106.244) = 1301.field_244
  Σ(106.218) = 1301.field_218  
  Σ(106.248) = 1301.field_248
  Σ(106.045) = 1301.field_045
  
Tax calculation:
  progressive_tax(total_salary, brackets) = שומה.שיעורים_רגילים
  Σ(special_taxes) = matches individual items in שומה
  yesef = (total_income - threshold) × 3% = שומה.מס_יסף
  gross = progressive + special + yesef = שומה.מס_ברוטו
  
Balance:
  gross - credits = tax_due = שומה.מס_מגיע
  tax_due - total_paid = שומה.יתרה
```

### Common Errors to Check
1. **Wrong top bracket**: Using 50% instead of 47% for labor income
2. **Missing ESOP**: Forgetting to add ESOP piruti to salary total
3. **Double-counting foreign tax**: Don't count in both credits AND payments
4. **מס יסף miscalculation**: Must use ALL income sources, not just salary
5. **Missing employer**: Forgetting a short-term employer
6. **Currency conversion**: Using wrong exchange rate for foreign income

## Step 6 — Report Package

### Documents to Submit
| Document | Hebrew | When Needed |
|----------|--------|-------------|
| Main form | טופס 1301 | Always (4 pages) |
| Income details | נספח פרוטים | Always |
| Expected assessment | השומה הצפויה | Always |
| Capital gains | נספח ג׳ / טופס 1324 | If sold securities |
| Foreign income | נספח ד׳ | If foreign income |
| Cover letter | מכתב לוואי | Best practice |
| 106 forms | טפסי 106 | Attach all |
| 867 forms | טפסי 867 | Attach all |
| Insurance certs | אישורי ביטוח | Attach all |
| Donation receipts | קבלות תרומות | If claiming |

## Step 7 — Tax Optimization

Read `references/tax-optimization.md` for detailed strategies.

**Quick wins:**
1. **Donations** — 35% credit, immediate effect
2. **Pension top-up** — deposit as עמית עצמאי on non-covered income
3. **Capital loss harvesting** — sell losing positions before Dec 31
4. **ESOP timing** — spread exercises across tax years to reduce מס יסף
5. **Advance payments** — pay מקדמות quarterly to avoid interest on balance

## Using Code for Calculation

When validating tax reports, ALWAYS use code (Python) rather than mental math. Israeli tax calculations involve many small numbers that compound errors. Key rules for the code:

```python
# CORRECT brackets for labor income (יגיעה אישית)
BRACKETS_LABOR = [
    (84_120, 0.10), (120_720, 0.14), (193_800, 0.20),
    (269_280, 0.31), (560_280, 0.35), (float('inf'), 0.47),
]
# The 50% bracket ONLY applies to passive income above 721,560

# Always round final results: Math.round() / round()
# Compare each line to the report — zero tolerance
```
