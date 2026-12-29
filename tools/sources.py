#!/usr/bin/env python3
"""Where each skill comes from. The data is sources.json.

  python3 tools/sources.py check          fail if a skill has no origin or SOURCES.md is stale
  python3 tools/sources.py write          rebuild SOURCES.md
  python3 tools/sources.py watch OUT.md   write what changed in the originals (no file if nothing)
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
STATUS = {"identical": "Same as the original", "changed": "Changed by us",
          "port": "Rewritten from the original", "own": "Ours"}


def git(where, *args):
    return subprocess.check_output(["git", "-C", str(where), *args], text=True, errors="replace").strip()


def markdown():
    ups = DATA["upstreams"]

    def row(name, link, entry):
        up = ups.get(entry["upstream"])
        if not up:
            origin, path, commit, licence = "This repository", "-", "-", "MIT"
        else:
            sha = up["commit"]
            origin = f"[{entry['upstream']}]({up['repo']})"
            path = "<br>".join(f"[`{p}`]({up['repo']}/tree/{sha}/{p})" for p in entry["paths"])
            commit, licence = f"`{sha[:7]}`", up["license"]
        note = f". {entry['note']}" if entry.get("note") else ""
        return f"| [`{name}`]({link}) | {origin} | {path} | {commit} | {licence} | {STATUS[entry['status']]}{note} |"

    head = "| {} | Original | Path there | Commit | Licence | State |\n|---|---|---|---|---|---|"
    out = ["# Where everything comes from", "",
           "Made from [sources.json](sources.json) with `python3 tools/sources.py write`. Do not edit by hand.", "",
           "The commit is the last one of the original that we compared and read. "
           "For rewritten skills it is the original's latest commit on the day we ported them.", "",
           "## Skills", "", head.format("Skill")]
    out += [row(s["skill"], f"claude-code/skills/{s['skill']}/SKILL.md", s) for s in DATA["skills"]]
    out += ["", "## Everything else", "", head.format("Folder or file")]
    for f in DATA["folders"]:
        first = f["folder"].split(",")[0]
        out.append(row(f["folder"], first, f))
    return "\n".join(out) + "\n"


def check():
    bad = []
    listed = [s["skill"] for s in DATA["skills"]]
    real = {p.name for p in (ROOT / "claude-code/skills").iterdir() if p.is_dir()}
    codex = {p.name.removeprefix("gamestudio-") for p in (ROOT / "skills-codex").iterdir() if p.is_dir()}
    bad += [f"skill without origin in sources.json: {s}" for s in sorted((real | codex) - set(listed))]
    bad += [f"in sources.json but not in claude-code/skills: {s}" for s in sorted(set(listed) - real)]
    bad += [f"listed twice: {s}" for s in sorted({s for s in listed if listed.count(s) > 1})]
    for s in DATA["skills"]:
        if s["status"] == "identical" and s["skill"] in real:
            if git(ROOT, "rev-parse", f"HEAD:claude-code/skills/{s['skill']}") != s["tree"]:
                bad.append(f"marked identical but edited (set status to changed): {s['skill']}")
    page = ROOT / "SOURCES.md"
    if not page.exists() or page.read_text(encoding="utf-8") != markdown():
        bad.append("SOURCES.md is stale: run python3 tools/sources.py write")
    for name in ("README.md", "LEEME.md", "SOURCES.md"):
        text = (ROOT / name).read_text(encoding="utf-8") if (ROOT / name).exists() else ""
        for link in re.findall(r'(?:\]\(|(?:src|href)=")([^)"\s]+)', text):
            target = link.split("#")[0].split("?")[0]
            if target and "://" not in target and not (ROOT / target).exists():
                bad.append(f"broken link in {name}: {link}")
    print("\n".join(bad) or f"ok: {len(real)} skills, all with an origin")
    return 1 if bad else 0


def quote(text):
    # Text from other people goes in an indented code block: no links, no @mentions, no way out.
    return "\n".join("    " + line for line in text.splitlines())


def watch(out):
    parts = []
    with tempfile.TemporaryDirectory() as tmp:
        for name, up in DATA["upstreams"].items():
            clone = Path(tmp) / name
            # Bare clone: nothing is checked out and nothing from the original ever runs.
            subprocess.check_call(["git", "clone", "--quiet", "--bare", up["repo"], str(clone)])
            entries = [e for e in DATA["skills"] + DATA["folders"] if e["upstream"] == name]
            paths = sorted({p for e in entries for p in e["paths"]})
            base, head = up["commit"], git(clone, "rev-parse", "HEAD")
            span = [f"{base}..{head}", "--", *paths]
            files = git(clone, "diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-status", *span)
            if not files:
                continue
            stat = git(clone, "diff", "--no-ext-diff", "--no-textconv", "--stat=100", *span)
            log = git(clone, "log", "--oneline", "--no-decorate", "-30", *span)
            ours = sorted({e.get("skill") or e["folder"] for e in entries
                           for line in files.splitlines() for p in e["paths"]
                           if (line.split("\t", 1)[1] + "/").startswith(p + "/")})
            parts.append("\n".join([
                f"## {name}", "",
                f"[Full diff]({up['repo']}/compare/{base}...{head}). New commit to record: `{head}`", "",
                "Ours to review (and their Codex copy): " + (", ".join(f"`{o}`" for o in ours)), "",
                "Commits:", "", quote(log[:5000]), "",
                "Files (A added, M modified, D deleted):", "", quote(files[:12000]), "",
                "Size of the change:", "", quote(stat[-8000:])]))
    if parts:
        intro = ("The originals changed. **Read the diff before copying anything**: these are instructions "
                 "that agents run with permissions. Nothing is merged by itself. When you have reviewed it, "
                 "update `commit` (and `tree` or `status`) in `sources.json` and run `python3 tools/sources.py write`.")
        Path(out).write_text("\n\n".join([intro, *parts])[:60000] + "\n", encoding="utf-8")
    print(f"{len(parts)} original(s) with changes")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "check":
        sys.exit(check())
    if cmd == "write":
        (ROOT / "SOURCES.md").write_text(markdown(), encoding="utf-8")
    elif cmd == "watch" and len(sys.argv) == 3:
        sys.exit(watch(sys.argv[2]))
    else:
        sys.exit(__doc__)
