# Document Collection Checklist

## Required Documents

### 1. טופס 106 — Employer Annual Certificate
**Source**: HR / payroll portal / arrives by mail by March
**One per employer** — including short-term employment within the year

| What to extract | Field # | Maps to 1301 | Notes |
|----------------|---------|-------------|-------|
| משכורת | 172/158 | שדה 158 | Gross salary including all benefits |
| שכר משמרות | 069/068 | שדה 068 | Only if industrial shift work |
| מס הכנסה שנוכה | 042 | שדה 042 | Income tax withheld |
| ביטוח לאומי עובד | — | reference | Not reported on 1301, but validates |
| דמי בריאות | — | reference | Not reported on 1301 |
| משכורת קובעת לקה״ש | 219/218 | שדה 218 | Salary base for education fund |
| הכנסה מבוטחת | 245/244 | שדה 244 | Insured income for pension |
| הפקדות מעביד לקצבה+פיצויים | 249/248 | שדה 248 | Employer pension+severance deposits |
| קצבה שכיר (ניכוי עובד) | 086/045 | שדה 045 | Employee pension deduction |
| ביטוח חיים | 036/081 | שדה 036 | Life insurance premium |
| ביטוח אובדן כושר | 112/113/206/207 | שדה 049/050 | Disability insurance |
| נקודות זיכוי | — | verify | Should match your entitlement |
| הפחתת הבראה | 012/011 | reference | Recreation pay deducted |
| שכר חייב ב.ל. | — | reference | Bituach Leumi base |

**Aggregation**: Sum each field across ALL 106 forms. Example:
```
1301.field_158 = Σ(emp1.158 + emp2.158 + esop.piruti) - accountant_fee
1301.field_042 = Σ(emp1.042 + emp2.042 + esop.042)
```

### 2. טופס 106 — ESOP/Trustee Certificate
**Source**: ESOP trustee (ESOP Management, E*Trade, Fidelity, etc.)
**Issued when**: Stock options/RSUs exercised or sold during tax year

| What to extract | Field # | Treatment |
|----------------|---------|-----------|
| ני״ע ס׳102 פירותי (הכנסת עבודה) | 172/158 | ADD to salary total — taxed progressively |
| ני״ע ס׳102 הוני | — | Capital gains at 25% — goes to נספח ג׳ |
| מס הכנסה שנוכה | 042 | ADD to withholding total |
| ביטוח לאומי | — | Reported separately, not on 1301 |
| תרומות | 237/037 | If trustee withheld donations |
| שכר חייב ב.ל. | — | Often lower than total — only piruti |
| סיום עבודה date | — | Indicates when trust distributed |

**Important**: ESOP 106 often shows BOTH piruti and honi. These are taxed at DIFFERENT rates:
- פירותי → progressive brackets (up to 47%)
- הוני → flat 25%
- The trustee withholds tax covering both, often at a conservative rate

### 3. טופס 867 — Israeli Broker Annual Report
**Source**: Israeli broker (ONE ZERO, IBI, מיטב, פועלים, etc.)
**Arrives**: February-April

| What to extract | Tax Rate | 1301 Field |
|----------------|----------|-----------|
| ריבית על ני״ע | 15% or 25% | שדה 157 or 060 |
| דיבידנד | 25% | שדה 141 |
| רווח הון ריאלי | 25% | נספח ג׳ |
| הפסד הון | — | נספח ג׳ (offset) |
| מס שנוכה במקור | — | שדה 043 or 087 |

**Note**: 867 already reports in NIS. No conversion needed.

### 4. Foreign Broker Annual Statement
**Source**: Interactive Brokers, eToro, Schwab, etc.
**You must calculate**: Convert to NIS yourself

| What to extract | Source in IB | Convert to NIS |
|----------------|-------------|---------------|
| Realized gains/losses | Activity Statement → Realized P&L | Each trade at שער יציג on trade date |
| Dividends | Activity Statement → Dividends | At שער יציג on payment date |
| Withholding tax | Activity Statement → Withholding | At שער יציג on payment date |
| Interest | Activity Statement → Interest | At שער יציג on accrual date |
| Commissions | Activity Statement → Commissions | Deductible from gains |
| Forex gains | Activity Statement → Forex P&L | Report separately |

**Goes to**: נספח ד׳ (foreign income appendix)
**Foreign tax paid** → זיכוי מס חו״ל (credit, not deduction)

### 5. Pension Certificate — אישור מס על הפקדות
**Source**: הפניקס, מגדל, הראל, מנורה, כלל — each pension fund
**Confirms**: Deposits made during year for pension credit calculation

| What to extract | Use |
|----------------|-----|
| הפקדה לקצבה מזכה | Pension credit calculation |
| הפקדה לקצבה מוכרת | Pension credit calculation |
| הפקדה עמית שכיר | שדה 045 validation |
| הפקדה מעביד | שדה 248 validation |
| Total cumulative deposits | הצהרת הון only |

### 6. Life Insurance Certificate — אישור מס על תשלום פרמיה
**Source**: Insurance company (הפניקס, הראל, מגדל etc.)

| What to extract | Use |
|----------------|-----|
| פרמיה לביטוח חיים (036/081) | שדה 036 — 25% credit |
| פרמיה לאובדן כושר עבודה (112/113) | שדה 049/050 — deduction |

### 7. Accountant Invoice — חשבונית רו״ח
**Deductible** from gross salary (reduces field 158).
Must be a valid tax invoice (חשבונית מס).

### 8. Donation Receipts — קבלות תרומות
**Source**: Recognized institutions (מוסד ציבורי מוכר לפי סעיף 46)
**Credit**: 35% of donation amount
**Ceiling**: 30% of taxable income or ₪9,493,000 (whichever lower)
**Minimum**: ₪190 per year to qualify

## Optional / Situational Documents

| Document | When Needed |
|----------|-------------|
| טופס 135 — מקדמות | If made advance tax payments |
| טופס 150 — הצהרת הון | If specifically requested by tax authority |
| טופס 1348 — תושב חוזר | If returning resident |
| טופס 858 — השקעה בחיפוש נפט | Rare |
| טופס 1504 — שותפות | If partner in partnership |
| טופס 1220 — משק חקלאי | If agricultural income |
| טופס 134 — הפרשות עודפות | Excess employer pension contributions |
| טופס 119 — לימודים אקדמיים | For academic study credit points |
| טופס 116ד — ילדים | Birth year child credit deferral |
| 1042-S (US) | US tax withheld on investments |

## Document Filing Timeline

```
January:     Start collecting. Request 106 from previous employers.
February:    Israeli brokers begin issuing 867s.
March:       All 106 forms should arrive. Pension/insurance certs available.
April:       Foreign broker statements available. Calculate NIS conversions.
May:         Compile all documents. Calculate. File by May 31 (or get extension).
June-Nov:    Extended deadline if represented by רו״ח.
```
