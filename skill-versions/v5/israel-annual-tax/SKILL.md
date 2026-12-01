---
name: israel-annual-tax
description: Prepare and check an Israeli individual annual tax return (דוח שנתי, טופס 1301) and the expected assessment (השומה הצפויה) for salaried employees with RSU/ESOP (סעיף 102), Israeli and foreign brokers (IBKR, 867, 1042-S), מס יסף, loss offsets (מגן מס), pension/life-insurance/donation credits. Use when the user has 106/867/broker/pension documents for a tax year, asks to compute a refund or balance due, to fill 1301, or to verify an accountant's draft.
---

# Israeli annual tax return — salaried + equity + brokers

Output is a draft for review by the taxpayer and their accountant, not a filed return and not a replacement for an accountant. Start every report or notes file with that sentence.

## Workflow

1. **Year first.** Read `references/year-rules.md`, then `references/years/<year>.md` for the tax year. Rules differ by year (brackets, ceilings, the 2025 capital surtax). Never reuse another year's numbers.
2. **Inventory every document** and classify it with `references/documents.md`. Write the list into your notes with the category of each file. Unreadable or password-protected PDF: try the passwords given, `qpdf --decrypt`, `pdftotext -layout`, then render pages to images with `pdftoppm -png -r 150` and read them. Interactive use: if a key number still cannot be read, ask the user for it instead of guessing.
3. **Extract facts** into `facts.json` (schema below). Every number gets a source line in notes (`file → field → value`).
4. **Compute** with `python3 scripts/taxcalc.py facts.json`. Never do bracket math by hand.
5. **Independent review (mandatory).** Spawn one reviewer subagent with the Agent/Task tool. Give it only: the docs folder path, your `facts.json`, and this brief: "For every number in facts.json, open the cited document and confirm the value and its category. Then list every document in the folder and say whether any tax-relevant amount is missing from facts.json or counted twice. Check: 102 ordinary vs capital split, pension deposits taken from 106 not from fund certificates, foreign items marked foreign, losses as capital_loss, accountant/representative fee invoice. Reply with a list of concrete corrections (field, current value, correct value, document) or 'no corrections'." Do not tell it your expected result. Save its reply to `review.md`. Apply only corrections it backs with a document, then rerun `python3 scripts/taxcalc.py facts.json --review review.md`. Without `--review` the calculator marks the result `DRAFT - not reviewed`; never report a DRAFT result.
6. **Sanity checks** (below), then write the requested output. Report the balance as: positive = to pay, negative = refund, excluding interest/linkage.

## facts.json

```json
{
  "tax_year": 2025,
  "salary": [{"source": "106 employer A", "amount": 0, "tax_withheld": 0}],
  "salary_deductions": [{"source": "accountant invoice", "amount": 0}],
  "capital": [{"source": "867 bank", "kind": "capital_gain|capital_loss|interest_15|interest_25|dividend_25|dividend_30",
               "amount": 0, "tax_withheld_il": 0, "foreign": false, "foreign_tax_paid": 0}],
  "carryforward_loss_in": 0,
  "credit_points": 2.25,
  "pension_employee_deposits": 0,
  "insured_income": 0,
  "life_insurance_premiums": 0,
  "donations": 0,
  "advance_payments": 0
}
```

All amounts in ILS. Capital losses are positive numbers with kind `capital_loss`.

## Mapping rules (the ones that move the result)

**Salary (יגיעה אישית)**
- One `salary` entry per 106: field 158/172 gross, field 042 tax withheld. Multiple employers in one year (job change, 161) → each employer withheld as if it was the only one, so a balance to pay is normal.
- Section 102 trustee 106 / ESOP report: the ordinary part (פירותי, "הכנסת עבודה") is salary with its own withholding. The capital-track gain (מסלול הוני) is **capital income at 25%**, `kind: capital_gain`, with the trustee's withholding in `tax_withheld_il`.
- A fee paid to an accountant / tax representative for preparing the return is deducted from salary income, VAT included (shown in the assessment appendix as "ניכוי שכ"ט רו"ח"). Take the total paid from the invoice into `salary_deductions`. Interactive use: if a representative files and no invoice is in the documents, ask for the amount.
- Check double counting: if the employer 106 already includes the equity income ("שווי מניות", "הכנסה ממניות"), the trustee report must not add it again. Duplicate files (`Copy of …`) are one document.

**Capital income (שיעורים מיוחדים)**
- 867 (Israeli bank/broker): gains, interest, dividends with the tax withheld per line. Israeli deposit interest unlinked → `interest_15`; interest on securities → `interest_25`.
- Foreign broker (IBKR etc.): realized gains/losses converted to ILS per the statement or the BOI rate on each trade date; dividends at 25% with `foreign: true` and US withholding (1042-S / "Withholding Tax") as `foreign_tax_paid`. No Israeli withholding on a foreign account.
- Loss offset (מגן מס), in this order (the calculator applies it — just mark every item `foreign` correctly):
  1. Foreign losses (section 29) first offset foreign gains, then foreign dividends/interest.
  2. What is left, plus Israeli losses, offsets Israeli and foreign capital gains (e.g. a foreign ESPP loss shields a 102 capital gain or a bank 867 gain → refund of the withheld 25%).
  3. Carried-forward losses from prior assessments offset only capital gains.
  4. Remaining current-year loss offsets Israeli dividends/interest taxed at ≤25%; the rest carries forward.
- Foreign tax credit: foreign tax paid, capped at Israeli tax on the foreign income left after step 1. A foreign loss that wipes out foreign dividends also wipes out their US-withholding credit.

**Credits (זיכויים)**
- Credit points: resident 2.25 (+0.5 woman, children, degrees, etc. — only from documents or the user).
- Pension (45א): employee deposits from 106 field 045/086 and insured income from 244/245. Pension-fund annual certificates usually repeat the same deposits — add only "הפקדות עצמאיות" or private policies not reported in a 106.
- Life insurance: 25% of private life/risk premiums from insurer tax certificates (אישור מס ביטוח חיים).
- Donations (סעיף 46): receipts from approved institutions; 35% credit when the yearly total ≥ the minimum; cap 30% of taxable income.

**Payments (ניכויים ותשלומים)**: all 106 field 042 + trustee withholding + 867 withholding + advance payments + allowed foreign tax credit.

## Sanity checks before writing

- `salary_income + capital_income_total = total_income`; `regular + special + surtax = gross_tax`; `gross_tax − credits = tax_due`; `tax_due − payments = balance`.
- Total salary withholding / salary ≈ effective rate 25–40% for incomes 400k–900k. Far off → a 106 was missed or double counted.
- Refund > 20k or payment > 20k: re-check 102 split, foreign losses, and multiple employers before reporting.
- Every document in the inventory is used or explicitly marked "not tax-relevant" (pension annual statements, quarterly reports, POA, 161 when severance is exempt/continuity).

## References

- `references/year-rules.md` — brackets, ceilings, credit values per year, what changed.
- `references/documents.md` — how to recognise each document and which fields to take.
