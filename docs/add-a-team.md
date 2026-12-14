# Add a team

Two edits. No code changes.

## 1. Copy one agent file

```bash
cp .claude/agents/writer.md .claude/agents/reviewer.md
```

In the new file, change:

- `name:` to the new team name (it must match the file name, for example `reviewer`)
- `description:` to one sentence about what the team owns. The control tower reads this to decide when to use it.
- `tools:` to the smallest list the team needs. Do not add the agent-spawning tool (rule 7: teams never call teams).
- The "Your job" section.

Keep the "Shared minimum rules" and "Result contract" sections as they are, except for `"team"` in the JSON example.

## 2. Add one row to the team table

In `CLAUDE.md`, under "Teams":

```markdown
| reviewer | `.claude/agents/reviewer.md` | Reviewing drafts against the brief before delivery |
```

## That is it

The report-check hook treats any agent with a file in `.claude/agents/` as a team, so the new team's reports are checked from its first run. Start a new Claude Code session (or run `/agents`) so the new agent is loaded.
