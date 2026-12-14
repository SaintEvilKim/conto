# Example: output of the recorded demo run

These files come from the run shown in the demo GIF, unedited:

- [`research-notes.md`](research-notes.md): the researcher's findings (saved in the run as `research/notes.md`)
- [`brief.md`](brief.md): the writer's one-page brief (saved in the run as `output/brief.md`)

## How it was run

A fresh copy of this template, Claude Code in print mode, one request:

```bash
claude -p "Compare 3 open-source note-taking apps (Joplin, Logseq, Trilium Notes) for a small team: researcher collects the facts with sources, then writer turns them into a one-page brief at output/brief.md. Reply in English." \
  --setting-sources project --strict-mcp-config --permission-mode acceptEdits \
  --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "WebSearch" "WebFetch" "Agent" "Task" \
  --disallowedTools "Bash" --output-format stream-json --verbose \
  --no-session-persistence --max-budget-usd 6
```

The flags only keep the run headless and limited to the tools the two teams need. The machine's own user-level `CLAUDE.md` was still loaded, as it would be for anyone.

What happened, in order: the control tower sent a brief to `researcher`, waited, sent a second brief to `writer` that pointed at the research notes, re-read the finished brief, and answered once. The report-check hook ran after each team:

```text
researcher   pass   status=pass artifacts=1 evidence=7
writer       pass   status=pass artifacts=1 evidence=3
```

Total API cost of the run: about $1.06. Wall time: about 4 minutes.

## The two result contracts

Copied from the run log. Absolute paths are shortened to project-relative paths; nothing else is changed.

```json
{
  "task_id": "unspecified (note-app research brief)",
  "team": "researcher",
  "status": "pass",
  "artifacts": ["research/notes.md"],
  "evidence": [
    "Opened https://github.com/laurent22/joplin/releases: latest v3.7.24 (19 Nov), pre-release v3.8.4 (26 Nov)",
    "Opened https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE (AGPL-3.0-or-later) and packages/server/LICENSE.md (Personal Use License)",
    "Opened https://joplinapp.org/help/apps/share_notebook, /help/apps/sync, /help/apps/import_export, /help/apps/clipper",
    "https://joplinapp.org/help/apps/sync/server/ returned 404",
    "Opened https://github.com/logseq/logseq/releases (2.0.4 Beta, 4 Dec, marked Latest), https://logseq.io/p/e3YDyX5AYr (split post, 24 Apr 2026), https://raw.githubusercontent.com/logseq/docs/master/db-version.md",
    "Opened https://github.com/TriliumNext/Trilium/releases (v0.108.1, 11 Dec), https://github.com/zadam/trilium (shows the TriliumNext README, AGPL-3.0), https://github.com/TriliumNext/Trilium/pull/7441 (closed unmerged 17 Nov 2025)",
    "Opened docs.triliumnotes.org pages: faq, attributes, protected-notes, web-clipper, backlinks"
  ],
  "unverified": [
    "Notebook sharing on self-hosted Joplin Server (docs page 404)",
    "Joplin Cloud Teams pricing and seats; whether Joplin clips store the source URL; an official Joplin web app",
    "Logseq Sync pricing, whether self-hosted sync is free, permission roles, official web clipper, two-way Markdown/DB sync status, current Android availability of the DB app",
    "Exact date and wording of zadam's repo transfer and rename (search snippets only)",
    "Trilium cipher discrepancy: AES-128 in the user guide vs AES-256 reportedly in the developer doc (not opened)"
  ],
  "handoff": "writer"
}
```

```json
{
  "task_id": "notes-app-brief-conto2",
  "team": "writer",
  "status": "pass",
  "artifacts": ["output/brief.md"],
  "evidence": [
    "Re-read the file: sections present are Bottom line, Comparison (table with license, maintenance, team collaboration, sync/encryption, source tracking), Risks and unverified items, Sources",
    "16 numbered source URLs, all taken from notes.md; every table row and risk bullet carries an inline [n] citation except 'backlinks via third-party plugins only' (plugin URLs not listed)",
    "Word count estimated by hand at roughly 470 words excluding URLs, not tool-counted"
  ],
  "unverified": [
    "Whether self-hosted Joplin Server supports notebook sharing",
    "Joplin Cloud Teams pricing and seat limits; whether the Joplin clipper keeps the source URL",
    "Logseq Sync pricing beyond $15/month sponsors, seat limits, whether self-hosted sync is free, role/permission model",
    "Trilium cipher (AES-128 vs AES-256)",
    "Exact word count (estimated, not tool-counted)"
  ],
  "handoff": "none"
}
```

The `summary` and `assumptions` fields are left out here for length; they are in the run log.

## What this run did not show

- The control tower wrote its briefs as plain prompts rather than filling every field of `templates/brief.md`, and it did not print a verification table. The rules ask for both; the model followed the spirit (scope, output path, "mark anything unverified") but not the exact form.
- The facts in the example files are as of the run date and were not re-checked for this README.
