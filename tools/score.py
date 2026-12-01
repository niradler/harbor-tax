import argparse
import json
from pathlib import Path


def load(job):
    rows = {}
    for trial in sorted(Path("jobs", job).glob("*__*")):
        task = trial.name.rsplit("__", 1)[0]
        rj = trial / "verifier" / "reward.json"
        dj = trial / "verifier" / "details.json"
        r = json.loads(rj.read_text()) if rj.exists() else None
        d = json.loads(dj.read_text()) if dj.exists() else {}
        rows.setdefault(task, []).append((r, d))
    return rows


def used_reviewer(trial):
    log = trial / "agent" / "claude-code.txt"
    if not log.exists():
        return False
    for line in log.open(errors="ignore"):
        if '"name":"Agent"' in line or '"name":"Task"' in line:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "assistant" and any(
                    b.get("type") == "tool_use" and b.get("name") in ("Agent", "Task")
                    for b in e.get("message", {}).get("content", []) if isinstance(b, dict)):
                return True
    return False


def summary(jobs):
    print("| job | trials | mean reward | balance within ₪100 | reviewer ran | avg cost $ | avg minutes |")
    print("|---|---|---|---|---|---|---|")
    for job in jobs:
        rows = []
        for trial in sorted(Path("jobs", job).glob("*__*")):
            res = trial / "result.json"
            rj = trial / "verifier" / "reward.json"
            if not res.exists():
                continue
            r = json.loads(res.read_text())
            rew = json.loads(rj.read_text()) if rj.exists() else {"reward": 0.0, "balance_ok": 0}
            ae = r.get("agent_execution") or {}
            mins = 0.0
            if ae.get("started_at") and ae.get("finished_at"):
                from datetime import datetime
                mins = (datetime.fromisoformat(ae["finished_at"]) - datetime.fromisoformat(ae["started_at"])).total_seconds() / 60
            cost = (r.get("agent_result") or {}).get("cost_usd") or 0.0
            rows.append((rew["reward"], rew["balance_ok"], used_reviewer(trial), cost, mins))
        if not rows:
            continue
        n = len(rows)
        print(f"| {job} | {n} | {sum(x[0] for x in rows) / n:.2f} | {sum(x[1] for x in rows)}/{n} | "
              f"{sum(x[2] for x in rows)}/{n} | {sum(x[3] for x in rows) / n:.2f} | {sum(x[4] for x in rows) / n:.1f} |")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Markdown score table for one or more Harbor jobs")
    p.add_argument("jobs", nargs="+")
    p.add_argument("--misses", action="store_true", help="also list wrong fields per trial")
    p.add_argument("--summary", action="store_true", help="one row per job: reward, balance, reviewer use, cost, time")
    a = p.parse_args()
    if a.summary:
        summary(a.jobs)
        raise SystemExit
    data = {j: load(j) for j in a.jobs}
    tasks = sorted({t for d in data.values() for t in d})
    print("| task | " + " | ".join(a.jobs) + " |")
    print("|---|" + "---|" * len(a.jobs))
    totals = {j: [] for j in a.jobs}
    for t in tasks:
        cells = []
        for j in a.jobs:
            trials = [r for r, _ in data[j].get(t, []) if r]
            if not trials:
                cells.append("–")
                continue
            avg = sum(r["reward"] for r in trials) / len(trials)
            bal = sum(r["balance_ok"] for r in trials)
            totals[j].append((avg, bal / len(trials)))
            cells.append(f"{avg:.2f} ({bal}/{len(trials)} bal)")
        print(f"| {t} | " + " | ".join(cells) + " |")
    print("| **mean** | " + " | ".join(
        f"**{sum(x for x, _ in v) / len(v):.2f}** ({sum(b for _, b in v) / len(v):.0%} bal)" if v else "–"
        for v in totals.values()) + " |")
    if a.misses:
        for j in a.jobs:
            for t, trials in data[j].items():
                for _, d in trials:
                    bad = {k: (v["got"], v["truth"]) for k, v in d.items() if isinstance(v, dict) and not v.get("ok")}
                    if bad:
                        print(f"\n{j} / {t}: " + ", ".join(f"{k} got {g} want {w}" for k, (g, w) in bad.items()))
