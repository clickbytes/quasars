"""Docs audit (port of seed's scripts/audit_docs.py, reduced): probe ids contiguous, plan/report pairs, experiment outputs, links, docs index.
Run: python scripts/audit_docs.py   (exit 1 on any problem)"""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def audit():
    bad = []
    ids = [int(m.group(1)) for l in (ROOT / "docs/probes.md").read_text(encoding="utf-8").splitlines() if (m := re.match(r"^\| (\d+) \|", l))]
    if sorted(ids) != list(range(1, len(ids) + 1)): bad.append(f"probe ids not contiguous: {ids}")
    it = ROOT / "docs/iterations"
    plans = {int(m.group(1)) for f in it.glob("iter-*.md") if (m := re.fullmatch(r"iter-(\d+)\.md", f.name))}
    reps = {int(m.group(1)) for f in it.glob("iter-*-report.md") if (m := re.fullmatch(r"iter-(\d+)-report\.md", f.name))}
    bad += [f"iteration {i} has a plan and no report" for i in sorted(plans - reps)]
    for d in (ROOT / "experiments").glob("20*-*"):
        if d.is_dir() and not list(d.glob("output*.txt")) + list(d.glob("*.csv")): bad.append(f"{d.name} has no output file")
    mds = list(ROOT.glob("docs/*.md")) + list(it.glob("*.md")) + [ROOT / "README.md"] + list(ROOT.glob("catalogue/*.md")) + list(ROOT.glob("data/*/README.md"))
    for md in mds:
        for m in re.finditer(r"\]\(([^)#\s]+\.md)", md.read_text(encoding="utf-8")):
            if not m.group(1).startswith("http") and not (md.parent / m.group(1)).resolve().exists(): bad.append(f"{md.relative_to(ROOT)}: broken link {m.group(1)}")
    idx = (ROOT / "docs/README.md").read_text(encoding="utf-8")
    bad += [f"docs/{f.name} not in docs/README.md" for f in sorted((ROOT / "docs").glob("*.md")) if f.name != "README.md" and f.name not in idx]
    for src in (ROOT / "data").iterdir():
        if src.is_dir() and src.name != "derived" and not (src / "README.md").exists(): bad.append(f"data/{src.name} has no README")
    return bad
if __name__ == "__main__":
    b = audit(); print("\n".join(b) if b else "audit clean"); sys.exit(1 if b else 0)
