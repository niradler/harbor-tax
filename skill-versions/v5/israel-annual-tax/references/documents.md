# Documents → facts

| Document | How to recognise | Take | Goes to |
|---|---|---|---|
| טופס 106 (employer) | "טופס 106", employer tax file, months worked | 158/172 gross, 042 withheld, 045/086 employee pension, 244/245 insured income | `salary[]`, pension fields |
| 106 from a section 102 trustee (ESOP, איסופ, IBI Trust, אקסלנס נאמנויות) | trustee name, "102", "פירותי"/"הוני" | ordinary part + its 042; capital-track gain + 25% withheld | `salary[]`; `capital[] capital_gain` |
| Trustee sales/856 report, "Annual Sales report", "RSU/ESPP Executions" (US employer portals) | lists vest/grant/sale dates and prices | cross-check only: ordinary vs capital split, already in the trustee 106 | — |
| 867 (Israeli bank/broker) | "867", "אישור ניכוי מס במקור" | per line: gain, interest, dividend, withheld; remaining losses | `capital[]` |
| IBKR Activity Statement / CSV | "Interactive Brokers", "Realized & Unrealized" | realized P/L (ILS at trade dates), dividends, withholding tax | `capital[] foreign: true` |
| 1042-S | "Form 1042-S" | box 2 gross income, box 7/10 US tax withheld (USD → ILS) | `foreign_tax_paid` |
| IBKR fx / dividends CSV | currency conversions, dividend list | ILS conversion support | — |
| Pension fund / קרן השתלמות annual statement (דוח שנתי מקוצר/מלא, דוח תקופתי) | balances, returns, fees | nothing unless it shows self-paid deposits | — |
| אישור מס פנסיה | "אישור מס" + pension | only "הפקדות עצמאיות" not in a 106 | `pension_employee_deposits` |
| אישור מס ביטוח חיים | life/risk premiums | premiums paid privately | `life_insurance_premiums` |
| Accountant / representative invoice (חשבונית שכ"ט רו"ח) | "שכר טרחה", "הכנת דוח שנתי" | total paid incl. VAT | `salary_deductions` |
| Donation receipt (סעיף 46) | "קבלה על תרומה", approved institution | amount | `donations` |
| Prior-year assessment / loss certificate | "הפסד הון מועבר", "אישור על הפסד הון" | carried-forward capital loss | `carryforward_loss_in` |
| 161 / 161א (retirement/severance) | "הודעת מעביד על פרישה" | severance paid vs exempt/continuity — usually no extra taxable income when continuity (רצף) is chosen | note only, unless taxable severance is shown |
| טופס 1301, השומה הצפויה, העתק דוח, נספח פרוטים | the return itself | a prior draft to verify against, never an input | — |
