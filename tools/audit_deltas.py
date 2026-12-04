"""What changed in the rules since an episode's artifacts were generated (for /ostep-audit).

Usage (from the project root):
    python tools/audit_deltas.py 04                 # baselines + rule diffs for script, scenes, code
    python tools/audit_deltas.py 04 --stage scenes  # one stage
    python tools/audit_deltas.py --all              # one line per episode: how many rule commits behind
    python tools/audit_deltas.py 04 --mark          # after an audit: record the rules as of now
    python tools/audit_deltas.py 04 --mark --stage code

Each stage of an episode (script -> scenes -> code) was produced by a skill and the series docs.
Its **baseline** is the rules commit it was last audited against (Ostep/Audit/ledger.json), or,
before any audit, the commit that created the artifact. The tool writes the diff of the stage's
rule sources from the baseline to the working tree into .cache/audit/<ep>/<stage>.diff, and
prints the commits in between, so the auditor reads only what is new to that episode.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIM = ROOT / "Ostep" / "Manim"
LEDGER = ROOT / "Ostep" / "Audit" / "ledger.json"
OUT = ROOT / ".cache" / "audit"

BIBLE = "Ostep/README.md"
STAGES = {
    "script": {"artifact": "Ostep/Scripts/{ep}.md",
               "rules": [".claude/skills/ostep-script", BIBLE]},
    "scenes": {"artifact": "Ostep/Scenes/{ep}.md",
               "rules": [".claude/skills/ostep-scenes", BIBLE]},
    "code":   {"artifact": "Ostep/Manim/{ep}",
               "rules": [".claude/skills/ostep-render", ".claude/skills/ostep-layout-review",
                         "ostep_lib/README.md", BIBLE]},
}


def git(*args) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout


def episodes() -> list[str]:
    return sorted(p.name for p in MANIM.iterdir() if p.is_dir() and not p.name.startswith("__"))


def resolve(arg: str) -> str:
    hits = [e for e in episodes() if e == arg or e.startswith(arg)]
    if len(hits) != 1:
        sys.exit(f"episode {arg!r}: {hits or 'no match'} (have {episodes()})")
    return hits[0]


def ledger() -> dict:
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {}


def baseline(ep: str, stage: str) -> tuple[str | None, str]:
    rec = ledger().get(ep, {}).get(stage)
    if rec:
        return rec["rules_at"], f"audited {rec['date']}"
    art = STAGES[stage]["artifact"].format(ep=ep)
    created = git("log", "--diff-filter=A", "--format=%h", "--", art).split()
    if not created:
        return None, "artifact not in git"
    return created[-1], "created"


def rule_commits(base: str, rules: list[str]) -> list[str]:
    return [l for l in git("log", "--format=%h %ad %s", "--date=short", f"{base}..HEAD", "--", *rules).splitlines() if l]


def report(ep: str, stage: str):
    st = STAGES[stage]
    art = st["artifact"].format(ep=ep)
    if not (ROOT / art).exists():
        print(f"[{stage}] {art}: missing, nothing to audit")
        return
    base, why = baseline(ep, stage)
    last = git("log", "-1", "--format=%h %ad %s", "--date=short", "--", art).strip()
    print(f"[{stage}] {art}")
    print(f"  baseline: {base or '-'} ({why}); artifact last touched: {last or 'uncommitted'}")
    if base is None:
        print("  no baseline: audit against the full current rules")
        return
    commits = rule_commits(base, st["rules"])
    diff = git("diff", "--unified=3", base, "--", *st["rules"])
    if not diff.strip():
        print("  rules unchanged since baseline: nothing new to apply")
        return
    out = OUT / ep / f"{stage}.diff"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(diff, encoding="utf-8")
    print(f"  {len(commits)} rule commit(s) since baseline (+ any uncommitted edits):")
    for c in commits:
        print(f"    {c}")
    stat = git("diff", "--stat", base, "--", *st["rules"]).strip().splitlines()
    for l in stat:
        print(f"    {l.strip()}")
    print(f"  diff: {out.relative_to(ROOT).as_posix()}")


def mark(ep: str, stages: list[str]):
    head = git("rev-parse", "--short", "HEAD").strip()
    date = git("log", "-1", "--format=%ad", "--date=short").strip()
    dirty = git("status", "--porcelain", "--", *{r for s in stages for r in STAGES[s]["rules"]}).strip()
    if dirty:
        print("! rule sources have uncommitted edits: commit them first, or the ledger points before them")
    data = ledger()
    for s in stages:
        data.setdefault(ep, {})[s] = {"rules_at": head, "date": date}
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ledger: {ep} {', '.join(stages)} -> rules at {head}")


def overview():
    for ep in episodes():
        parts = []
        for s, st in STAGES.items():
            if not (ROOT / st["artifact"].format(ep=ep)).exists():
                parts.append(f"{s} -")
                continue
            base, why = baseline(ep, s)
            n = len(rule_commits(base, st["rules"])) if base else "?"
            parts.append(f"{s} {n}{'*' if why.startswith('audited') else ''}")
        print(f"{ep:28s} " + "  ".join(f"{p:10s}" for p in parts))
    print("(rule commits behind per stage; * = counted from the last audit, else from creation)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", nargs="?")
    ap.add_argument("--stage", choices=STAGES)
    ap.add_argument("--all", action="store_true", help="overview of every episode")
    ap.add_argument("--mark", action="store_true", help="record that the stage(s) now follow the current rules")
    a = ap.parse_args()
    if a.all or not a.episode:
        overview()
        return
    ep = resolve(a.episode)
    stages = [a.stage] if a.stage else list(STAGES)
    if a.mark:
        mark(ep, stages)
        return
    for s in stages:
        report(ep, s)


if __name__ == "__main__":
    main()
