import json
import sys
from pathlib import Path

WEIGHTS = {
    "balance": 3,
    "tax_due": 2,
    "gross_tax": 1,
    "surtax": 1,
    "credits_total": 1,
    "payments_total": 1,
    "total_income": 1,
    "salary_income": 1,
    "capital_income_total": 1,
    "regular_rate_tax": 1,
    "special_rate_tax": 1,
}


def tolerance(field, truth):
    return 100 if field == "balance" else max(100, abs(truth) * 0.005)


def grade(result, answer):
    fields = {}
    for f in WEIGHTS:
        got = result.get(f)
        ok = isinstance(got, (int, float)) and abs(got - answer[f]) <= tolerance(f, answer[f])
        fields[f] = {"truth": answer[f], "got": got, "ok": ok}
    score = sum(WEIGHTS[f] for f, v in fields.items() if v["ok"]) / sum(WEIGHTS.values())
    return score, fields


def main(result_path, answer_path, logs_dir):
    logs = Path(logs_dir)
    logs.mkdir(parents=True, exist_ok=True)
    answer = json.loads(Path(answer_path).read_text())
    try:
        result = json.loads(Path(result_path).read_text())
    except (OSError, ValueError) as e:
        (logs / "reward.json").write_text(json.dumps({"reward": 0.0, "balance_ok": 0, "fields_ok": 0}))
        (logs / "details.json").write_text(json.dumps({"error": str(e)}))
        return
    score, fields = grade(result, answer)
    (logs / "reward.json").write_text(json.dumps({
        "reward": round(score, 4),
        "balance_ok": int(fields["balance"]["ok"]),
        "fields_ok": sum(v["ok"] for v in fields.values()),
    }))
    (logs / "details.json").write_text(json.dumps(fields, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-check":
        ans = {f: 1000 for f in WEIGHTS}
        assert grade(dict(ans), ans)[0] == 1.0
        assert grade({**ans, "balance": 1101}, ans)[0] == 1 - 3 / 14
        assert grade({}, ans)[0] == 0.0
        print("grade self-check ok")
    else:
        main(*sys.argv[1:4])
