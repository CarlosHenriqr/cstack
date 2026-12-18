#!/usr/bin/env python3
"""cstack invariants: the checks that would have caught v0.6.0.
Run before every release: python3 tools/check-invariants.py"""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
fail = []
skills = sorted(p.name for p in (R/"skills").iterdir() if p.is_dir())
for name in skills:
    f = R/"skills"/name/"SKILL.md"
    if not f.exists(): fail.append(f"{name}: missing SKILL.md"); continue
    head = f.read_text()[:600]
    if f"name: {name}" not in head: fail.append(f"{name}: frontmatter name mismatch")
    if "description:" not in head: fail.append(f"{name}: missing description")
mode = (R/"skills/cstack-mode/SKILL.md").read_text()
readme = (R/"README.md").read_text()
for name in skills:
    if name != "cstack-mode" and f"`{name}`" not in mode:
        fail.append(f"{name}: not routed in cstack-mode")
    if f"skills/{name}/SKILL.md" not in readme:
        fail.append(f"{name}: missing from README table")
versions = {json.loads((R/f).read_text())["version"] for f in
            [".claude-plugin/plugin.json", ".codex-plugin/plugin.json"]}
versions.add(json.loads((R/".claude-plugin/marketplace.json").read_text())["plugins"][0]["version"])
if len(versions) != 1: fail.append(f"version mismatch across manifests: {versions}")
else:
    v = versions.pop()
    if f"## {v} " not in (R/"CHANGES.md").read_text():
        fail.append(f"CHANGES.md has no entry for {v}")
for agent in ["cstack-agent", "cstack-reviewer"]:
    if not (R/"agents"/f"{agent}.md").exists(): fail.append(f"missing agents/{agent}.md")
print("\n".join(fail) if fail else f"ok — {len(skills)} skills, invariants hold")
sys.exit(1 if fail else 0)
