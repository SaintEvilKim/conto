<h1 align="center">Conto</h1>

<p align="center"><b>AI agents that show receipts.</b></p>

<p align="center">
A Claude Code template with one control tower and three teams.<br>
Teams do not get to say "done". They hand back file paths and evidence,<br>
and the control tower checks them before you see an answer.
</p>

<p align="center">
<b>1</b> control tower · <b>3</b> teams · <b>7</b> rules · <b>1</b> report-check hook
</p>

<p align="center"><a href="README.ko.md">한국어</a></p>

<p align="center">
  <img src="assets/demo.gif" alt="Conto demo: one request, a brief table to the researcher, result contracts with artifacts and evidence, the report-check hook passing each one, a brief table to the writer, the control tower's verification table, the final brief" width="900">
</p>
<p align="center"><sub>Recorded from a real run, trimmed and sped up; local paths shortened. The run's actual output is in <a href="examples/">examples/</a>.</sub></p>

## Quick start

You need [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) and Python 3 (for the hook). The hook tries `python3`, then `python`, so a Windows setup where only `python` works is fine.

```bash
git clone https://github.com/SaintEvilKim/conto.git my-project
cd my-project
claude
```

The same three commands work in Windows PowerShell and Git Bash. To keep your own copy on GitHub, click **Use this template** on the repository page, create your repository, and clone that one instead (`git clone https://github.com/<you>/<your-repo>.git my-project`).

First check that the rules are loaded. Ask `Which CLAUDE.md files did you load?` The answer should include this project's `CLAUDE.md` (first heading: "Conto: the control tower"). If it does not, quit and start `claude` again from inside the project folder.

Then ask for something that needs more than one kind of work, for example:

```text
Compare 3 open-source note-taking apps for a small team: researcher collects the facts with sources, then writer turns them into a one-page brief at output/brief.md.
```

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <img src="assets/architecture-light.svg" alt="You send one request to Conto, the control tower. Conto sends a written brief to researcher, writer, or builder. Each team returns a result contract that the report-check hook inspects, and Conto verifies the receipts before answering." width="900">
</picture>

1. **Analyze.** Conto restates the goal, the deliverable, and how it will know the work is done.
2. **Assign.** Each hand-off is a written brief ([`templates/brief.md`](templates/brief.md)), not a loose prompt.
3. **Verify.** Each team ends with a JSON result contract. A hook checks its shape and paths; Conto checks the rest and shows you a verification table.
4. **Report once.** You get one answer: what was delivered, where it is, how it was checked, what is still unverified.

```text
.
├── CLAUDE.md                  # Conto: workflow and the 7 rules
├── .claude/
│   ├── agents/
│   │   ├── researcher.md      # facts with sources
│   │   ├── writer.md          # documents and briefs
│   │   └── builder.md         # code and automation
│   ├── hooks/check_report.py  # report-check hook (standard library only)
│   └── settings.json          # wires the hook to SubagentStop
├── templates/brief.md         # the hand-off form
├── docs/                      # how-it-works.md, add-a-team.md
├── examples/                  # output of the recorded demo run
└── tests/                     # hook unit tests
```

More detail: [`docs/how-it-works.md`](docs/how-it-works.md).

## Why not just a YouTube tutorial setup?

Most of the 8 tutorials and posts we reviewed teach how to *create* subagents: roles, prompts, which tools each one gets. That part is the easy part, and Conto does it too. What they mostly did not cover is how the work comes back and gets checked. Conto fixes a set of operating rules in one template:

| Rule | What it means | Where it lives |
|---|---|---|
| Result contract | Every team ends with `status`, `artifacts`, `evidence`, `unverified`. | [`CLAUDE.md`](CLAUDE.md) rule 2, each [agent file](.claude/agents/researcher.md) |
| Control tower verifies | Artifact paths must exist, `pass` needs evidence, you get a verification table. | [`CLAUDE.md`](CLAUDE.md) rule 3 |
| Blocked goes up, with an owner | A stuck team returns `blocked` and names who owns the missing piece, instead of guessing. | [`CLAUDE.md`](CLAUDE.md) rule 4, agent shared rule 5 |
| Protected text is locked | Sentences you wrote are copied character for character; fixes are suggested, not applied. | [`CLAUDE.md`](CLAUDE.md) rule 5, [`templates/brief.md`](templates/brief.md) |
| Checkpoint long work | Multi-step work writes a progress file and saves before returning on a limit. | [`CLAUDE.md`](CLAUDE.md) rule 6, agent shared rule 4 |
| Report-check hook | A `SubagentStop` hook checks the contract and sends a bad report back once. | [`.claude/hooks/check_report.py`](.claude/hooks/check_report.py), [`.claude/settings.json`](.claude/settings.json) |
| Teams never call teams | Written as a rule: only the control tower delegates. | [`CLAUDE.md`](CLAUDE.md) rule 7, agent shared rule 6 |

In the 8 tutorials and posts we reviewed, we did not find protected-text locking, a hook that checks report format, or checkpointing written as a rule; verification contracts and `blocked` escalation appeared only in looser forms. None of these ideas is new on its own, and other templates combine several of them (for example [claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow)). The point of Conto is the combination, fixed in one small template you can read in ten minutes.

## Add a team

Copy one agent file and add one row to the team table in `CLAUDE.md`. The hook checks any agent that has a file in `.claude/agents/`, so the new team is covered from its first run. Steps: [`docs/add-a-team.md`](docs/add-a-team.md).

## Limitations

- **It uses more tokens.** Every hand-off is a separate subagent with its own context, and verification is extra work. The demo run (two teams, 33 web lookups) cost about $1.07 in API usage.
- **It needs Claude Code.** The agents, hook wiring, and `CLAUDE.md` are Claude Code conventions.
- **The hook checks shape, not quality.** It knows a file exists, not whether the file is good. That is still the control tower's job, and yours.
- **The rules work only when `CLAUDE.md` is loaded.** Start Claude Code in the project folder and ask which `CLAUDE.md` files it loaded. Early demo runs made from another location did not load it, and their answers had no brief or verification tables.
- **Rules are instructions, not guarantees.** The control tower is a model following `CLAUDE.md`, so it can still skip a team or a step. The hook checks the teams' reports; the verification table is where you check the control tower.
- **It started as one person's setup.** This is a generalized version of a structure used day to day for a one-person office. Expect to adjust the rules to your own work.

## Run the hook tests

```bash
python3 -m unittest discover -s tests -v   # macOS, Linux
python -m unittest discover -s tests -v    # Windows (PowerShell or Git Bash)
```

On Windows, `python3` is often only a Microsoft Store shortcut and fails, so use `python`. The run should end with `OK`.

## License

[MIT](LICENSE)
