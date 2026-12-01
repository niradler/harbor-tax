# Form 1301 — Complete Field Guide

## Page 1: Personal Details + Declarations

### Section א — General Details (פרטים כלליים)
| Field | Description | How to fill |
|-------|------------|-------------|
| משרד שומה | Tax office | Based on residential address |
| שנת מס | Tax year | Year being reported |
| הדוח הוא על | Whose income | Mark: הכנסותי בלבד (single) or הכנסותי והכנסות בן/בת זוגי (married joint) |

**Checkboxes — mark if applicable:**
- כספים בחו״ל בשווי > 2,086,000 ₪ → if foreign accounts exceed threshold
- הכנסה חייבת > 721,560 ₪ (2025) → triggers מס יסף reporting
- מחזור מכירות מני״ע > 2,810,000 ₪ → if securities turnover exceeds threshold
- הכנסות מאינטרנט → online income
- מטבע וירטואלי → crypto

### Section ב — Personal Details (פרטים אישיים)
| Field | Description |
|-------|------------|
| מצב משפחתי | Marital status: רווק/נשוי/גרוש/אלמן/פרוד |
| מספר זהות | ID number |
| שם, כתובת | Name, address |
| שמות המעבידים | List employer names + תיק ניכויים numbers |
| מספר חשבון בנק | For refund deposit |

## Page 2: Income

### Section ג — Labor Income (הכנסות מיגיעה אישית)
| Field # | Name | Source | When to fill |
|---------|------|--------|-------------|
| 158 | משכורת/שכר עבודה | Σ(106.field_158) - accountant_fee | Always for employees |
| 068 | משכורת משמרות | 106.field_068 | Only industrial shift workers |
| 258 | קצבאות | 106 if applicable | Retirement/disability pension |
| 358 | פרישה | Severance/retirement package | If received lump sum |

**Important**: ESOP פירותי goes into field 158 (part of salary total).

### Section ד — Regular Rate Income
| Field # | Name | When |
|---------|------|------|
| 170/150 | הכנסה מעסק/משלח יד | Self-employed (rare for שכירים) |
| 172/158 | See section ג | — |
| 059 | כנס בית | Rental income from house company |
| 159 | חברת בית | "Transparent company" income |
| 167 | הכנסות אחרות | Other non-labor income |

### Section ה — Special Rate Income (הכנסות בשיעורי מס מיוחדים)
**This is where investment income goes:**

| Field # | Name | Rate | Source |
|---------|------|------|--------|
| 150 | ריבית 15% | 15% | 867 — bank deposits interest |
| 060 | ריבית 15% deposits | 15% | 867 — savings plan interest |
| 157 | ריבית ני״ע 25% | 25% | 867 — securities interest |
| 141 | דיבידנד 25% | 25% | 867 / broker — dividends |
| 055 | דיבידנד 30% | 30% | For בעל מניות מהותי (>10% holder) |
| 174 | דיבידנד 20% | 20% | From approved/preferred enterprise |
| 335 | שכ״ד 10% | 10% | Residential rental income |
| 222 | שכ״ד 15% חו״ל | 15% | Foreign rental income |
| 050 | ריבית 35% | 35% | Related party interest |

### Section ח — Capital Gains (רווח הון)
| Field # | Name | Notes |
|---------|------|-------|
| 054 | מספר טופסי רווח הון | How many capital gain forms attached |
| 056 | סה״כ מכירות | Total sale proceeds |
| 256 | מכירות מני״ע סחירים | Securities sales total |

**Detail goes to נספח ג׳** — not on the main form.

### Section ט — Foreign Income
| Field # | Name | Notes |
|---------|------|-------|
| 020 | סה״כ הכנסות חו״ל | Total foreign income |

**Detail goes to נספח ד׳.**

## Page 3: Deductions + Credits

### Section י — Exempt Income
| Field # | Name | When |
|---------|------|------|
| 041 | פטור ס׳ 9(5) — עיוור/נכה | Disability exemption |
| 042 | שכ״ד פטור | Rental income up to ceiling |
| 044 | קצבאות פטורות | Exempt pensions |
| 046 | סה״כ פטורים | Total exempt income |

### Section יב — Deductions (ניכויים)
| Field # | Name | Source | Calculation |
|---------|------|--------|-------------|
| 244 | הכנסה מבוטחת | Σ(106.field_244) | Sum from all employers |
| 218 | משכורת קובעת לקה״ש | Σ(106.field_218) | Sum from all employers |
| 248 | הפקדות מעביד לקצבה | Σ(106.field_248) | Sum from all employers |
| 045 | קצבה שכיר | Σ(106.field_045) | Employee pension deduction |
| 036 | ביטוח חיים | Insurance certificate | Premium paid |
| 049 | אובדן כושר — עצמאי | Insurance cert | If self-employed portion |
| 050 | אובדן כושר — שכיר | 106/insurance cert | From salary |
| 051 | קה״ש עצמאי | — | Self-employed education fund |
| 052 | משכורת לקה״ש מעביד | = field 218 | Same as determining wage |
| 058 | הכנסה מבוטחת | = field 244 | Same as insured income |
| 059 | הפקדות מעביד לקצבה | = field 248 | Same |

### Section יג — Credit Points (נקודות זיכוי)
| Field # | Name | Points |
|---------|------|--------|
| 054 | תושב | 2.25 (standard) |
| 056 | בן/בת זוג | If spouse qualifies |
| 064 | ילדים | See tax-tables.md |
| 061 | הורה יחיד | 1.0 if single parent |
| 069 | עולה חדש | Declining schedule |
| 071 | חייל משוחרר | 2.0 for 3 years |
| 072 | לימודים | 1.0 year after degree |

### Section יד — Personal Credits (זיכויים אישיים)
| Field # | Name | Credit Rate | Source |
|---------|------|------------|--------|
| 036/081 | ביטוח חיים | 25% of premium | Insurance certificate |
| 045/086 | קצבה שכיר | 35% of qualifying amount | Complex calculation |
| 078 | תרומות | 35% of amount | Donation receipts |
| 079 | הנצחת זיכרון | 35% | Memorial expenses |
| 081 | תושב אילת | Special | Eilat residents |

## Page 4: Withholding + Summary

### Section טו — Withholding (ניכוי במקור)
| Field # | Name | Source |
|---------|------|--------|
| 042 (294) | ניכוי ממשכורת | Σ(all 106.field_042) — total salary withholding |
| 043 | ניכוי ממקור אחר | 867 withholding on interest/dividends |
| 040 | ניכוי במקור — אישורים | Other withholding certificates |
| 087 | סה״כ ניכויים | Total withholding (excl. advances) |
| 088 | מס שבח | Capital gains tax paid on real estate |
| — | זיכוי מס חו״ל | Foreign tax credit (from נספח ד׳) |

### Summary Fields (חישוב סופי)
These appear on the שומה הצפויה, not directly on 1301:

| Item | Calculation |
|------|-------------|
| הכנסה חייבת | Total taxable income (all sources) |
| מס ברוטו | Progressive + special + יסף |
| זיכויים | Credit points + personal credits |
| מס מגיע | Gross tax - credits |
| שולם/נוכה | Total withholding + foreign tax |
| יתרה | Tax due - paid (positive = owe, negative = refund) |

## Appendices (נספחים)

### נספח פרוטים
Breaks down every income line by source (employer name + amount).
Must match the totals in the main form.

### נספח ג׳ — Capital Gains (טופס 1324)
| Section | Content |
|---------|---------|
| רווח הון מני״ע בארץ | Israeli securities gains/losses |
| רווח הון מני״ע בחו״ל | Foreign securities gains/losses |
| דיבידנד | Dividend detail by source |
| ריבית | Interest detail by source |
| סיכום | Net taxable amounts per rate |

### נספח ד׳ — Foreign Income
| Section | Content |
|---------|---------|
| הכנסות מחו״ל | Country, type, amount in NIS |
| מס ששולם בחו״ל | Foreign tax paid (for credit) |
| זיכוי מס זר | Calculated credit (limited to Israeli tax on same income) |

### השומה הצפויה — Expected Assessment
Summary document showing:
- Total income per category
- Tax calculation breakdown
- Credits applied
- Withholding reconciliation
- Final balance (owe or refund)
