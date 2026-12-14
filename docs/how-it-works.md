# How it works

## The pieces

| File | Loaded by | Role |
|---|---|---|
| `CLAUDE.md` | the main Claude Code session | Makes the session act as the control tower: analyze, assign, verify, report once. Holds the 7 rules. |
| `.claude/agents/*.md` | Claude Code subagents | One file per team: allowed tools, shared minimum rules, result contract. |
| `templates/brief.md` | the control tower | The fields every hand-off must fill. |
| `.claude/settings.json` | Claude Code | Registers the report-check hook on `SubagentStop`. |
| `.claude/hooks/check_report.py` | the hook | Checks each team's final message automatically. |

## One request, end to end

```
user request
  -> control tower (CLAUDE.md)      restates goal, picks teams, fills a brief per hand-off
  -> team subagent                   does the work, saves files, ends with a result contract
  -> SubagentStop hook               keys? status? artifact paths exist? pass has evidence?
       problem -> team is sent back once with the list
  -> control tower                   re-checks the contract, builds a verification table
  -> one answer to the user          deliverable, paths, checks, what is unverified
```

For a sequence (researcher then writer), the control tower passes the researcher's artifact path as an input in the writer's brief. Teams never call each other.

## The result contract

```json
{
  "task_id": "RES-0001",
  "team": "researcher",
  "status": "pass | fail | blocked | needs_review",
  "summary": "one paragraph",
  "artifacts": ["paths that must exist"],
  "evidence": ["what was actually run or opened"],
  "assumptions": [],
  "unverified": [],
  "handoff": "next team or none"
}
```

- `pass` means the success criteria were checked, not that work was attempted.
- `blocked` names who owns the missing piece, so the control tower can route it instead of letting the team guess.
- `unverified` is where honest gaps go. A short `unverified` list is better than a `pass` that hides one.

## The hook

`check_report.py` reads the hook input from stdin (`agent_type`, `last_assistant_message`, `stop_hook_active`, `cwd`) and:

1. Skips agents that have no file in `.claude/agents/` (built-in agents are not teams).
2. Finds the last JSON block in the message.
3. Checks the required keys, the `status` value, that each `artifacts` path exists (relative paths are resolved against `$CLAUDE_PROJECT_DIR`), and that `pass` has evidence.
4. On a problem, prints `{"decision": "block", "reason": "..."}` so the team gets one chance to fix its report. When it stops again (`stop_hook_active` is true), the hook lets it through and logs the remaining problems for the control tower.
5. Appends one tab-separated line to `.claude/hooks/report-check.log`.

It uses only the Python standard library. The command in `settings.json` tries `python3` and falls back to `python`, so it runs on macOS, Linux, and Windows (where `python3` can be a store stub).

Run the tests:

```bash
python3 -m unittest discover -s tests -v   # macOS, Linux
python -m unittest discover -s tests -v    # Windows (PowerShell or Git Bash)
```

## What the hook does not do

It checks shape and paths, not quality. Whether the evidence actually supports the claim is the control tower's job (rule 3), and in the end yours.
