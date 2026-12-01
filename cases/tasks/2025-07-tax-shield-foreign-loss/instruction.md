You are preparing the Israeli annual income tax return (דוח שנתי, טופס 1301) for tax year 2025
for one resident individual. Every source document you have is in /app/docs.

Compute the expected tax assessment (השומה הצפויה) the Israel Tax Authority would issue for this return,
filing separately (נפרד), and write it to /app/output/result.json with exactly these integer ILS fields:

{
  "tax_year": 2025,
  "salary_income": 0,          // הכנסה מיגיעה אישית - משכורת (all employers + 102 ordinary/פירותי part)
  "capital_income_total": 0,   // all income taxed at special rates: interest, dividends, capital gains (Israeli + foreign), after loss offsets
  "total_income": 0,           // סה"כ הכנסות
  "regular_rate_tax": 0,       // מס בשיעורים רגילים (progressive brackets)
  "special_rate_tax": 0,       // מס בשיעורים מיוחדים (15%/25%/30% etc.), excluding surtax
  "surtax": 0,                 // מס יסף
  "gross_tax": 0,              // המס ברוטו = regular + special + surtax
  "credits_total": 0,          // סה"כ הזיכויים (credit points, life insurance, pension, donations, ...)
  "tax_due": 0,                // מס מגיע = gross_tax - credits_total
  "payments_total": 0,         // ניכויים ותשלומים: all tax withheld in Israel + allowed foreign tax credit
  "balance": 0                 // tax_due - payments_total; positive = to pay, negative = refund. Exclude interest/linkage.
}

Also write /app/output/notes.md listing every number you used and its source document, and any assumption you made.
You cannot ask the taxpayer questions; if a value is unreadable, make the most reasonable assumption and record it.
