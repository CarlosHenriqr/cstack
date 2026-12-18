#!/usr/bin/env python3
"""cstack SessionStart hook: route the session through cstack-mode."""
import json
context = (
    "cstack is installed. Route work through the cstack-mode skill: "
    "triage by complexity and size, pick the playbook, copy its Steps "
    "into the todolist (skipped steps stay with `skip: <reason>`), and "
    "work under the principles — evidence before prose, prove it don't "
    "claim it, less code higher quality, short wins. Simple tasks go "
    "direct; understand-first goes to why, design to architect, "
    "contested design to arena, cleanup to unslop, delivery docs to "
    "document-delivery. Delegate to cstack-agent / cstack-reviewer, "
    "not generic subagents."
)
print(json.dumps({"hookSpecificOutput": {
    "hookEventName": "SessionStart", "additionalContext": context}}))
