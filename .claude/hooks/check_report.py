#!/usr/bin/env python3
"""SubagentStop hook: check a team's result contract before the control tower sees it.

A "team" is any agent with a file in .claude/agents/<name>.md, so a new team is
checked as soon as its file exists. Checks on the team's last message:
  - a JSON result block exists and has every required key
  - status is one of pass / fail / blocked / needs_review
  - every path in artifacts exists (absolute, or relative to the project root)
  - status "pass" comes with at least one evidence line
On a problem the team is sent back once with the list (decision "block").
If it stops again (stop_hook_active), it passes and the problems stay in the log
for the control tower. Every run appends one line to report-check.log.
Standard library only. Never fails the session: errors exit 0 with no output.
"""
import datetime
import json
import os
import re
import sys

sys.dont_write_bytecode = True

REQUIRED = ("task_id", "team", "status", "summary", "artifacts",
            "evidence", "assumptions", "unverified", "handoff")
STATUSES = ("pass", "fail", "blocked", "needs_review")
FENCE = re.compile(r"```(?:json)?\s*\n(.*?)\n\s*```", re.S)
LOG = None  # set in main(): <project root>/.claude/hooks/report-check.log


def find_contract(text):
    """Return the last JSON object in the message that looks like a result contract."""
    candidates = [m.group(1) for m in FENCE.finditer(text)]
    for block in reversed(candidates):
        try:
            obj = json.loads(block)
        except ValueError:
            continue
        if isinstance(obj, dict):
            return obj
    # No fenced block: try bare objects, last one first.
    decoder = json.JSONDecoder()
    for start in reversed([i for i, ch in enumerate(text) if ch == "{"]):
        try:
            obj, _ = decoder.raw_decode(text[start:])
        except ValueError:
            continue
        if isinstance(obj, dict) and ("status" in obj or "task_id" in obj):
            return obj
    return None


def problems(contract, root):
    if contract is None:
        return ["no JSON result block found at the end of the report"]
    found = []
    missing = [k for k in REQUIRED if k not in contract]
    if missing:
        found.append("missing keys: " + ", ".join(missing))
    status = contract.get("status")
    if "status" in contract and status not in STATUSES:
        found.append("status must be one of %s, got %r" % (" / ".join(STATUSES), status))
    artifacts = contract.get("artifacts", [])
    if not isinstance(artifacts, list):
        found.append("artifacts must be a list of paths")
        artifacts = []
    for path in artifacts:
        full = os.path.join(root, os.path.expanduser(str(path)))
        if not os.path.exists(full):
            found.append("artifact not found: %s" % path)
    evidence = contract.get("evidence")
    if status == "pass" and not evidence:
        found.append("status is pass but evidence is empty (treat as needs_review)")
    return found


def log(*cols):
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    line = "\t".join([stamp] + [str(c).replace("\t", " ").replace("\n", " ") for c in cols])
    if LOG is None:
        return
    try:
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def main():
    global LOG
    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    agent = data.get("agent_type") or ""
    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    LOG = os.path.join(root, ".claude", "hooks", "report-check.log")
    if not agent or not os.path.isfile(os.path.join(root, ".claude", "agents", agent + ".md")):
        log(agent or "-", "-", "skip: not a team agent")
        return
    message = data.get("last_assistant_message")
    if not isinstance(message, str):
        log(agent, "-", "skip: no last_assistant_message in hook input")
        return

    contract = find_contract(message)
    found = problems(contract, root)
    task_id = (contract or {}).get("task_id", "-")
    if not found:
        log(agent, task_id, "pass", "status=%s artifacts=%d evidence=%d" % (
            contract.get("status"), len(contract.get("artifacts") or []),
            len(contract.get("evidence") or [])))
        return
    if data.get("stop_hook_active"):
        log(agent, task_id, "pass-with-problems (second stop)", " | ".join(found))
        return
    log(agent, task_id, "sent back", " | ".join(found))
    reason = ("[report check] Your final message must end with a valid result contract. "
              "Fix these and send the final report again (put anything you cannot fix in "
              "\"unverified\"): " + " / ".join(found))
    out = json.dumps({"decision": "block", "reason": reason})
    sys.stdout.buffer.write(out.encode("utf-8") + b"\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # fail open: a broken hook must not break the session
        log("-", "-", "error", repr(exc))
    sys.exit(0)
