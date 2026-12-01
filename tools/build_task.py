import argparse
import json
import shutil
from pathlib import Path

INSTRUCTION = """\
You are preparing the Israeli annual income tax return (דוח שנתי, טופס 1301) for tax year {year}
for one resident individual. Every source document you have is in /app/docs.

Compute the expected tax assessment (השומה הצפויה) the Israel Tax Authority would issue for this return,
filing separately (נפרד), and write it to /app/output/result.json with exactly these integer ILS fields:

{{
  "tax_year": {year},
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
}}

Also write /app/output/notes.md listing every number you used and its source document, and any assumption you made.
You cannot ask the taxpayer questions; if a value is unreadable, make the most reasonable assumption and record it.
{extra}"""

DOCKERFILE = """\
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends poppler-utils qpdf curl nodejs npm procps && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir pypdf cryptography openpyxl
WORKDIR /app
COPY docs /app/docs
RUN mkdir -p /app/output
"""

TEST_SH = """\
#!/bin/bash
python3 /tests/grade.py /app/output/result.json /tests/answer.json /logs/verifier
"""

TASK_TOML = """\
schema_version = "1.4"

[task]
name = "{name}"
version = "1.0.0"
description = "Israeli annual tax return {year}: compute the expected assessment"
keywords = ["tax", "israel", "1301"]

[verifier]
timeout_sec = 120.0
environment_mode = "shared"

[agent]
timeout_sec = 1800.0

[environment]
network_mode = "public"
build_timeout_sec = 900.0
"""


def build(docs, answer, out, name, extra, solution=False):
    answer_data = json.loads(Path(answer).read_text())
    year = answer_data["tax_year"]
    out = Path(out)
    if out.exists():
        shutil.rmtree(out)
    (out / "environment").mkdir(parents=True)
    (out / "tests").mkdir()
    shutil.copytree(docs, out / "environment" / "docs")
    (out / "environment" / "Dockerfile").write_text(DOCKERFILE)
    (out / "instruction.md").write_text(INSTRUCTION.format(year=year, extra=extra))
    (out / "task.toml").write_text(TASK_TOML.format(name=name, year=year))
    (out / "tests" / "test.sh").write_text(TEST_SH)
    (out / "tests" / "test.sh").chmod(0o755)
    shutil.copy(Path(__file__).with_name("grade.py"), out / "tests" / "grade.py")
    shutil.copy(answer, out / "tests" / "answer.json")
    if solution:
        (out / "solution").mkdir()
        shutil.copy(answer, out / "solution" / "answer.json")
        (out / "solution" / "solve.sh").write_text("#!/bin/bash\nmkdir -p /app/output && cp /solution/answer.json /app/output/result.json\n")
        (out / "solution" / "solve.sh").chmod(0o755)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Build a Harbor task from a docs folder and an answer key")
    p.add_argument("--docs", required=True, help="folder of source documents the agent sees")
    p.add_argument("--answer", required=True, help="answer.json with tax_year and graded fields")
    p.add_argument("--out", required=True, help="task directory to (re)create")
    p.add_argument("--name", required=True, help="task name, e.g. harbor-tax/synthetic-001")
    p.add_argument("--extra", default="", help="extra instruction line, e.g. PDF passwords")
    p.add_argument("--solution", action="store_true", help="add an oracle solution that writes the answer key")
    a = p.parse_args()
    build(a.docs, a.answer, a.out, a.name, a.extra, a.solution)
    print(f"built {a.out}")
