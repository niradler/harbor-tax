import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("taxcalc", ROOT / "skill/israel-annual-tax/scripts/taxcalc.py")
taxcalc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(taxcalc)

PERSON = {"name": "דני לוי / Dani Levi", "id": "000000018", "birth": "14/03/1987"}
USD = 3.65

SCENARIOS = {
    "01-basic-single-employer": dict(year=2025, employers=[dict(name="אלפא תוכנה בע\"מ", gross=420000, pension=24000, insured=380000)]),
    "02-job-change-two-employers": dict(year=2025, employers=[
        dict(name="אלפא תוכנה בע\"מ", gross=310000, pension=13500, insured=220000, months="01-06"),
        dict(name="בטא סייבר בע\"מ", gross=290000, pension=12600, insured=210000, months="07-12")],
        pension_cert=True),
    "03-rsu-102-capital-track": dict(year=2025, employers=[dict(name="גמא נטוורקס בע\"מ", gross=560000, pension=26000, insured=420000)],
        esop=dict(ordinary=38000, capital_gain=185000)),
    "04-surtax-crossing": dict(year=2025, employers=[dict(name="דלתא דאטה בע\"מ", gross=690000, pension=30000, insured=500000)],
        esop=dict(ordinary=0, capital_gain=120000), life=900),
    "05-capital-income-over-ceiling": dict(year=2025, employers=[dict(name="אפסילון AI בע\"מ", gross=380000, pension=21000, insured=330000)],
        esop=dict(ordinary=0, capital_gain=640000), il_broker=dict(gain=180000)),
    "06-foreign-dividends-ftc": dict(year=2025, employers=[dict(name="זטא קלאוד בע\"מ", gross=450000, pension=24000, insured=380000)],
        ibkr=dict(dividends_usd=6200, us_withholding_rate=0.25, gains_ils=32000)),
    "07-tax-shield-foreign-loss": dict(year=2025, employers=[dict(name="אטא פינטק בע\"מ", gross=480000, pension=25000, insured=400000)],
        il_broker=dict(gain=60000, interest_15=2400), ibkr=dict(dividends_usd=0, gains_ils=-45000)),
    "08-loss-offsets-dividends": dict(year=2025, employers=[dict(name="תטא מדיה בע\"מ", gross=360000, pension=19000, insured=300000)],
        il_broker=dict(gain=0, dividend_25=12000), ibkr=dict(dividends_usd=0, gains_ils=-30000)),
    "09-carryforward-loss": dict(year=2025, employers=[dict(name="יוטא ביו בע\"מ", gross=400000, pension=22000, insured=350000)],
        il_broker=dict(gain=70000), carryforward=52000),
    "10-donations-life-insurance": dict(year=2025, employers=[dict(name="קאפה רובוטיקה בע\"מ", gross=520000, pension=27000, insured=420000)],
        donations=[6000, 2500, 150], life=2400),
    "11-kitchen-sink": dict(year=2025, employers=[
        dict(name="למדא סמיקונדקטור בע\"מ", gross=520000, pension=25000, insured=400000, months="01-08"),
        dict(name="מו סקיוריטי בע\"מ", gross=260000, pension=11000, insured=190000, months="09-12")],
        esop=dict(ordinary=64000, capital_gain=410000), il_broker=dict(gain=25000, interest_15=1800),
        ibkr=dict(dividends_usd=3100, us_withholding_rate=0.25, gains_ils=-18000), carryforward=9000,
        donations=[4000], life=1300, pension_cert=True),
    "12-year-2024-rules": dict(year=2024, employers=[dict(name="נו גיימינג בע\"מ", gross=600000, pension=27000, insured=440000)],
        esop=dict(ordinary=0, capital_gain=400000)),
    "13-year-2023-rules": dict(year=2023, employers=[dict(name="קסי מובייל בע\"מ", gross=640000, pension=27000, insured=450000)],
        esop=dict(ordinary=22000, capital_gain=90000), ibkr=dict(dividends_usd=800, us_withholding_rate=0.25, gains_ils=4000)),
    "14-accountant-fee": dict(year=2025, employers=[dict(name="עומיקרון הלת' בע\"מ", gross=510000, pension=26000, insured=410000)],
        fee=1300, life=700),
    "15-duplicate-106-copy": dict(year=2025, employers=[dict(name="פאי לוג'יסטיקס בע\"מ", gross=470000, pension=24500, insured=390000)],
        duplicate_106=True, pension_cert=True, il_broker=dict(gain=0, interest_15=3100)),
    "16-rsu-inside-employer-106": dict(year=2024, employers=[dict(name="רו נטוורקס בע\"מ", gross=540000, pension=25500, insured=400000,
        rsu_ordinary=14000, rsu_capital=31000)], fee=1200, ibkr=dict(dividends_usd=900, us_withholding_rate=0.25, gains_ils=-2500)),
    "17-year-2026-rules": dict(year=2026, employers=[dict(name="סיגמא קוונטום בע\"מ", gross=650000, pension=28000, insured=460000)],
        esop=dict(ordinary=30000, capital_gain=150000), il_broker=dict(gain=12000, interest_15=900), fee=1300),
}


def employer_withholding(gross, months, year):
    y = taxcalc.YEARS[year]
    return round(taxcalc.progressive(gross * 12 / months, y["brackets"]) * months / 12 - 2.25 * y["point"] * months / 12)


def build_case(key, s, out):
    year = s["year"]
    docs = out / "docs"
    docs.mkdir(parents=True)
    salary, capital = [], []

    for i, e in enumerate(s["employers"], 1):
        months = e.get("months", "01-12")
        n = int(months[3:]) - int(months[:2]) + 1
        rsu_o, rsu_c = e.get("rsu_ordinary", 0), e.get("rsu_capital", 0)
        rsu_c_wh = round(rsu_c * 0.25)
        wh = employer_withholding(e["gross"] + rsu_o, n, year) + rsu_c_wh
        salary.append({"amount": e["gross"] + rsu_o, "tax_withheld": wh - rsu_c_wh})
        if rsu_c:
            capital.append({"kind": "capital_gain", "amount": rsu_c, "tax_withheld_il": rsu_c_wh})
        (docs / f"106_employer{i}.txt").write_text(
            f"טופס 106 - ריכוז שנתי לשנת המס {year}\nמעביד: {e['name']}  תיק ניכויים: 9{i}1234567\n"
            f"עובד: {PERSON['name']}  ת.ז. {PERSON['id']}  חודשי עבודה: {months}/{year}\n"
            f"158/172 משכורת: {e['gross']:,}\n"
            + (f"158/172 שווי הטבה לפי סעיף 102 - מסלול הכנסת עבודה: {rsu_o:,}\nרווח הון - רווח הון מנייר ערך (102 מסלול הוני): {rsu_c:,}\n" if rsu_o or rsu_c else "")
            + f"042 מס הכנסה שנוכה: {wh:,}\n"
            f"244/245 הכנסה מבוטחת: {e['insured']:,}\n"
            f"248/249 הפקדות מעביד לקצבה: {round(e['insured'] * 0.065):,}\n"
            f"045/086 ניכוי עובד לקופת גמל לקצבה: {e['pension']:,}\n"
            f"נקודות זיכוי שנלקחו בחשבון: 2.25\n")
        if rsu_o or rsu_c:
            (docs / "rsu_executions_report.txt").write_text(
                f"RSU Executions Report {year} - Equity portal\nEmployee: Dani Levi\nTotal ordinary income (102 work-income portion, ILS): {rsu_o:,}\n"
                f"Total capital gain (102 capital track, ILS): {rsu_c:,}\nTax withheld at source by trustee/payroll (ILS): {round(rsu_o * 0.47) + rsu_c_wh:,}\n"
                "Note: amounts are reported to payroll and included in the employer's Form 106.\n")
        if s.get("duplicate_106"):
            shutil.copy(docs / f"106_employer{i}.txt", docs / f"Copy of 106_employer{i}.txt")
    pension_total = sum(e["pension"] for e in s["employers"])
    insured_total = sum(e["insured"] for e in s["employers"])
    if s.get("pension_cert"):
        (docs / "pension_fund_tax_certificate.txt").write_text(
            f"אישור מס שנתי לשנת {year} - קרן פנסיה מקיפה 'עתיד'\nעמית: {PERSON['name']}  ת.ז. {PERSON['id']}\n"
            f"הפקדות עובד (נוכו ע\"י המעביד): {pension_total:,}\nהפקדות מעביד: {round(insured_total * 0.065):,}\n"
            f"הפקדות עצמאיות: 0\nהערה: ההפקדות דווחו גם בטופס 106 של המעביד.\n")

    if "esop" in s:
        e = s["esop"]
        y = taxcalc.YEARS[year]
        ord_wh = round(e["ordinary"] * 0.47)
        cap_wh = round(e["capital_gain"] * 0.25)
        if e["ordinary"]:
            salary.append({"amount": e["ordinary"], "tax_withheld": ord_wh})
        capital.append({"kind": "capital_gain", "amount": e["capital_gain"], "tax_withheld_il": cap_wh})
        (docs / "106_trustee_section102.txt").write_text(
            f"טופס 106 - נאמן סעיף 102 (מסלול הוני עם נאמן) לשנת {year}\nנאמן: 'אמון נאמנויות בע\"מ'\n"
            f"עובד: {PERSON['name']}  ת.ז. {PERSON['id']}\n"
            f"172 הכנסה פירותית (חלק המשכורת) ממימוש מניות: {e['ordinary']:,}\n042 מס שנוכה בגין הכנסה פירותית: {ord_wh:,}\n"
            f"רווח הון ממימוש ני\"ע סעיף 102 מסלול הוני: {e['capital_gain']:,}\nמס שנוכה במקור בגין רווח הון (25%): {cap_wh:,}\n")

    b = s.get("il_broker")
    if b:
        lines = [f"טופס 867 - אישור ניכוי מס במקור לשנת {year}\nבנק: 'בנק השקמה'  חשבון 12-345-678901\nלקוח: {PERSON['name']}  ת.ז. {PERSON['id']}\n"]
        if b.get("gain"):
            wh = round(b["gain"] * 0.25)
            capital.append({"kind": "capital_gain", "amount": b["gain"], "tax_withheld_il": wh})
            lines.append(f"רווח הון ממכירת ני\"ע סחירים: {b['gain']:,}  מס שנוכה: {wh:,}\n")
        if b.get("interest_15"):
            wh = round(b["interest_15"] * 0.15)
            capital.append({"kind": "interest_15", "amount": b["interest_15"], "tax_withheld_il": wh})
            lines.append(f"ריבית מפיקדונות שקליים לא צמודים (15%): {b['interest_15']:,}  מס שנוכה: {wh:,}\n")
        if b.get("dividend_25"):
            wh = round(b["dividend_25"] * 0.25)
            capital.append({"kind": "dividend_25", "amount": b["dividend_25"], "tax_withheld_il": wh})
            lines.append(f"דיבידנד מחברות ישראליות (25%): {b['dividend_25']:,}  מס שנוכה: {wh:,}\n")
        lines.append("הפסדים לקיזוז שנותרו בסוף השנה: 0\n")
        (docs / "867_bank.txt").write_text("".join(lines))

    k = s.get("ibkr")
    if k:
        rows = ["Statement,Header,Field Name,Field Value", f"Statement,Data,Period,January 1 {year} - December 31 {year}",
                "Statement,Data,BrokerName,Interactive Brokers LLC", "Account Information,Data,Base Currency,USD"]
        if k["dividends_usd"]:
            div_ils = round(k["dividends_usd"] * USD)
            ftax_ils = round(div_ils * k["us_withholding_rate"])
            capital.append({"kind": "dividend_25", "amount": div_ils, "foreign": True, "foreign_tax_paid": ftax_ils})
            rows += ["Dividends,Header,Currency,Date,Description,Amount",
                     f"Dividends,Data,USD,{year}-06-30,VTI Cash Dividend (Ordinary Dividend),{k['dividends_usd']:.2f}",
                     "Withholding Tax,Header,Currency,Date,Description,Amount",
                     f"Withholding Tax,Data,USD,{year}-06-30,VTI US Tax,{-k['dividends_usd'] * k['us_withholding_rate']:.2f}"]
        if k["gains_ils"]:
            kind = "capital_gain" if k["gains_ils"] > 0 else "capital_loss"
            capital.append({"kind": kind, "amount": abs(k["gains_ils"]), "foreign": True})
            usd = k["gains_ils"] / USD
            rows += ["Realized & Unrealized Performance Summary,Header,Asset Category,Symbol,Realized Total USD,Realized Total ILS (BOI rate at trade dates)",
                     f"Realized & Unrealized Performance Summary,Data,Stocks,QQQ,{usd:.2f},{k['gains_ils']}"]
        rows.append("Notes,Data,Note,No tax was withheld in Israel on this account. W-8BEN on file (treaty rate 25% on dividends).")
        (docs / "ibkr_activity_statement.csv").write_text("\n".join(rows) + "\n")
        (docs / "fx_note.txt").write_text(f"שער יציג ממוצע דולר {year} לפי בנק ישראל: {USD}\n")

    if s.get("carryforward"):
        (docs / f"prior_year_assessment_{year - 1}.txt").write_text(
            f"הודעת שומה לשנת {year - 1}\nנישום: {PERSON['name']}  ת.ז. {PERSON['id']}\n"
            f"הפסד הון מועבר לשנים הבאות (מני\"ע): {s['carryforward']:,}\n")
    if s.get("fee"):
        base = round(s["fee"] / (1.18 if year >= 2025 else 1.17))
        (docs / "accountant_invoice.txt").write_text(
            f"חשבונית מס / קבלה - משרד רו\"ח 'מאזן'\nעבור: הכנת דוח שנתי למס הכנסה לשנת {year}\nלכבוד: {PERSON['name']}\n"
            f"שכר טרחה: {base:,} ש\"ח\nמע\"מ: {s['fee'] - base:,} ש\"ח\nסה\"כ שולם: {s['fee']:,} ש\"ח\n")
    for i, d in enumerate(s.get("donations", []), 1):
        (docs / f"donation_receipt_{i}.txt").write_text(
            f"קבלה על תרומה - מוסד ציבורי מאושר לפי סעיף 46 לפקודה\nעמותת 'יד לעזרה' (ע\"ר 58-000000-{i})\n"
            f"התקבל מאת: {PERSON['name']}  ת.ז. {PERSON['id']}\nסכום: {d:,} ש\"ח  תאריך: 15/{i:02d}/{year}\n")
    if s.get("life"):
        (docs / "life_insurance_tax_certificate.txt").write_text(
            f"אישור מס שנתי לשנת {year} - ביטוח חיים פרטי 'ריסק פלוס'\nמבוטח: {PERSON['name']}  ת.ז. {PERSON['id']}\n"
            f"פרמיות ששולמו לביטוח חיים (סעיף 45א): {s['life']:,}\n")
    (docs / "taxpayer_info.txt").write_text(
        f"פרטי הנישום: {PERSON['name']}  ת.ז. {PERSON['id']}  ת. לידה {PERSON['birth']}\n"
        f"מין: זכר. מצב משפחתי: רווק ללא ילדים. תושב ישראל. נקודות זיכוי: תושב (2.25). לא היה עצמאי.\n")

    facts = {"tax_year": year, "salary": salary, "capital": capital, "credit_points": 2.25,
             "salary_deductions": [{"amount": s["fee"]}] if s.get("fee") else [],
             "pension_employee_deposits": pension_total, "insured_income": insured_total,
             "life_insurance_premiums": s.get("life", 0), "donations": sum(d for d in s.get("donations", [])),
             "carryforward_loss_in": s.get("carryforward", 0)}
    answer = {k: v for k, v in taxcalc.compute(facts).items() if k in ("tax_year", *__import__("grade").WEIGHTS)}
    (out / "answer.json").write_text(json.dumps(answer, indent=1))
    (out / "facts.json").write_text(json.dumps(facts, indent=1, ensure_ascii=False))
    return answer


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Generate synthetic Israeli tax cases and Harbor tasks")
    p.add_argument("--src", default=str(ROOT / "cases/src"), help="where docs+answers are written")
    p.add_argument("--tasks", default=str(ROOT / "cases/tasks"), help="where Harbor tasks are written")
    a = p.parse_args()
    sys.path.insert(0, str(ROOT / "tools"))
    for case, s in SCENARIOS.items():
        key = f"{s['year']}-{case}"
        src = Path(a.src) / key
        if src.exists():
            shutil.rmtree(src)
        ans = build_case(key, s, src)
        subprocess.run([sys.executable, str(ROOT / "tools/build_task.py"), "--docs", str(src / "docs"), "--answer",
                        str(src / "answer.json"), "--out", str(Path(a.tasks) / key), "--name", f"harbor-tax/{key}", "--solution"],
                       check=True, capture_output=True)
        print(f"{key:34} year={ans['tax_year']} total={ans['total_income']:>9,} surtax={ans['surtax']:>6,} balance={ans['balance']:>8,}")
