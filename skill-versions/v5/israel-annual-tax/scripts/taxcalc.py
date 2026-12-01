import argparse
import json
import sys
from pathlib import Path

YEARS = {
    2023: dict(
        brackets=[(81480, .10), (116760, .14), (187440, .20), (260520, .31), (542160, .35), (698280, .47), (None, .47)],
        surtax_threshold=698280, capital_surtax=0.0, point=2820, pension_ceiling=112800, donation_min=200,
    ),
    2024: dict(
        brackets=[(84120, .10), (120720, .14), (193800, .20), (269280, .31), (560280, .35), (721560, .47), (None, .47)],
        surtax_threshold=721560, capital_surtax=0.0, point=2904, pension_ceiling=116400, donation_min=207,
    ),
    2025: dict(
        brackets=[(84120, .10), (120720, .14), (193800, .20), (269280, .31), (560280, .35), (721560, .47), (None, .47)],
        surtax_threshold=721560, capital_surtax=0.02, point=2904, pension_ceiling=116400, donation_min=207,
    ),
    2026: dict(
        brackets=[(84120, .10), (120720, .14), (228000, .20), (301200, .31), (560280, .35), (721560, .47), (None, .47)],
        surtax_threshold=721560, capital_surtax=0.02, point=2904, pension_ceiling=116400, donation_min=207,
    ),
}

CAPITAL_RATES = {"interest_15": .15, "interest_25": .25, "dividend_25": .25, "dividend_30": .30, "capital_gain": .25}
LOSS_OFFSETTABLE = ("dividend_25", "interest_25")


def progressive(income, brackets):
    tax, low = 0.0, 0
    for high, rate in brackets:
        top = income if high is None else min(income, high)
        if top > low:
            tax += (top - low) * rate
        if high is None or income <= high:
            break
        low = high
    return tax


def net_capital(items, carryforward_in):
    def total(kind, foreign):
        return sum(i["amount"] for i in items if i["kind"] == kind and bool(i.get("foreign")) == foreign)

    b = {(k, f): total(k, f) for k in CAPITAL_RATES for f in (True, False)}
    foreign_loss = total("capital_loss", True)
    for key in [("capital_gain", True)] + [(k, True) for k in LOSS_OFFSETTABLE]:
        take = min(foreign_loss, b[key])
        b[key] -= take
        foreign_loss -= take
    loss = foreign_loss + total("capital_loss", False)
    for key in [("capital_gain", False), ("capital_gain", True)]:
        take = min(loss, b[key])
        b[key] -= take
        loss -= take
    used_cf = 0.0
    for key in [("capital_gain", False), ("capital_gain", True)]:
        take = min(carryforward_in - used_cf, b[key])
        b[key] -= take
        used_cf += take
    for key in [(k, False) for k in LOSS_OFFSETTABLE]:
        take = min(loss, b[key])
        b[key] -= take
        loss -= take
    buckets = {k: b[(k, True)] + b[(k, False)] for k in CAPITAL_RATES}
    foreign_tax_cap = sum(b[(k, True)] * CAPITAL_RATES[k] for k in CAPITAL_RATES)
    return buckets, loss + carryforward_in - used_cf, foreign_tax_cap


def compute(f):
    y = YEARS[f["tax_year"]]
    salary = sum(s["amount"] for s in f.get("salary", [])) - sum(d["amount"] for d in f.get("salary_deductions", []))
    caps = f.get("capital", [])
    buckets, cf_out, foreign_tax_cap = net_capital(caps, f.get("carryforward_loss_in", 0))
    capital_total = sum(buckets.values())
    total = salary + capital_total

    regular = progressive(salary, y["brackets"])
    special = sum(buckets[k] * CAPITAL_RATES[k] for k in buckets)
    surtax = max(0.0, total - y["surtax_threshold"]) * 0.03
    surtax += max(0.0, capital_total - y["surtax_threshold"]) * y["capital_surtax"]
    gross = regular + special + surtax

    points = f.get("credit_points", 2.25) * y["point"]
    life = f.get("life_insurance_premiums", 0) * 0.25
    pension_base = min(f.get("pension_employee_deposits", 0), 0.07 * min(f.get("insured_income", 0), y["pension_ceiling"]))
    pension = pension_base * 0.35
    donations = f.get("donations", 0)
    donation = 0.35 * min(donations, 0.30 * total) if donations >= y["donation_min"] else 0.0
    credits = points + life + pension + donation
    tax_due = max(0.0, gross - credits)

    ftc = min(sum(i.get("foreign_tax_paid", 0) for i in caps if i.get("foreign")), foreign_tax_cap)
    withheld = sum(s.get("tax_withheld", 0) for s in f.get("salary", []))
    withheld += sum(i.get("tax_withheld_il", 0) for i in caps)
    payments = withheld + ftc + f.get("advance_payments", 0)

    r = round
    return {
        "tax_year": f["tax_year"],
        "salary_income": r(salary),
        "capital_income_total": r(capital_total),
        "total_income": r(total),
        "regular_rate_tax": r(regular),
        "special_rate_tax": r(special),
        "surtax": r(surtax),
        "gross_tax": r(gross),
        "credits_total": r(credits),
        "tax_due": r(tax_due),
        "payments_total": r(payments),
        "balance": r(tax_due) - r(payments),
        "carryforward_loss_out": r(cf_out),
        "credit_breakdown": {"points": r(points), "life_insurance": r(life), "pension": r(pension), "donations": r(donation)},
    }


def real_checks():
    path = Path(__file__).resolve().parents[3] / "private" / "real_checks.json"
    return json.loads(path.read_text()) if path.exists() else []


def self_check():
    checks = real_checks()
    for facts, expected in checks:
        got = compute(facts)
        for k, v in expected.items():
            assert abs(got[k] - v) <= 2, (facts["tax_year"], k, got[k], v)
    b, cf, _ = net_capital([{"kind": "capital_gain", "amount": 1000}, {"kind": "capital_loss", "amount": 3000},
                            {"kind": "dividend_25", "amount": 500}], 0)
    assert b["capital_gain"] == 0 and b["dividend_25"] == 0 and cf == 1500
    b, cf, _ = net_capital([{"kind": "capital_gain", "amount": 1000}, {"kind": "dividend_25", "amount": 500}], 4000)
    assert b["capital_gain"] == 0 and b["dividend_25"] == 500 and cf == 3000
    big = compute({"tax_year": 2025, "capital": [{"kind": "capital_gain", "amount": 1000000}]})
    assert big["surtax"] == round((1000000 - 721560) * 0.05)
    b, cf, cap = net_capital([{"kind": "capital_gain", "amount": 20000}, {"kind": "capital_loss", "amount": 1500, "foreign": True},
                              {"kind": "dividend_25", "amount": 800, "foreign": True}, {"kind": "capital_gain", "amount": 100, "foreign": True}], 0)
    assert b["capital_gain"] == 20000 - 600 and b["dividend_25"] == 0 and cap == 0
    assert round(progressive(800000, YEARS[2025]["brackets"]) - progressive(800000, YEARS[2026]["brackets"])) == 5039
    fee = compute({"tax_year": 2025, "salary": [{"amount": 300000}], "salary_deductions": [{"amount": 1300}]})
    assert fee["salary_income"] == 298700
    print(f"taxcalc self-check ok ({len(checks)} real assessments reproduced)")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Israeli individual annual tax assessment from normalized facts JSON")
    p.add_argument("facts", nargs="?", help="facts.json path (omit with --self-check)")
    p.add_argument("--self-check", action="store_true")
    p.add_argument("--review", help="reviewer subagent reply file; without it the result is marked DRAFT")
    a = p.parse_args()
    if a.self_check:
        self_check()
    elif a.facts:
        out = compute(json.load(open(a.facts)))
        if not (a.review and Path(a.review).is_file() and Path(a.review).stat().st_size > 0):
            out["status"] = "DRAFT - not reviewed"
            print("NOT FINAL: run the independent reviewer subagent (SKILL.md step 5), save its reply to review.md, "
                  "apply backed corrections, then rerun with --review review.md", file=sys.stderr)
        else:
            out["status"] = "reviewed"
        json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
        print()
    else:
        p.error("facts path required")
