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

The flags only keep the run headless and limited to the tools the two teams need. Before the run, a one-turn question with no tools confirmed that Claude Code had loaded this project's `CLAUDE.md` (the machine's user-level `CLAUDE.md` was loaded as well, as it would be for anyone).

What happened, in order: the control tower read `templates/brief.md`, sent `researcher` a brief starting with `Brief: RES-0001` and all 14 fields filled, waited, re-read `research/notes.md`, sent `writer` a second 14-field brief (`WRI-0001`) that pointed at the notes, re-read the finished brief, and answered once. The report-check hook ran after each team:

```text
researcher   RES-0001   pass   status=pass artifacts=2 evidence=12
writer       WRI-0001   pass   status=needs_review artifacts=1 evidence=6
```

The final answer ended with the verification table, as the control tower wrote it:

```text
## Verification
| Team | Artifact | Exists | Evidence | Status | Unverified |
|---|---|---|---|---|---|
| researcher | research/notes.md | yes, re-read | 12 | pass | 8 |
| researcher | research/progress.md | yes, listed | 12 | pass | 8 |
| writer | output/brief.md | yes, re-read | 6 | pass (length unmeasured) | 2 |
```

The `Evidence` and `Unverified` counts match the two result contracts below.

Total API cost of the run: about $1.07. Wall time: about 4 minutes. The researcher made 33 web lookups (29 fetches, 4 searches).

## The two result contracts

Copied from the run log. The absolute path in the writer's `artifacts` is shortened to a project-relative path; nothing else is changed.

```json
{
  "task_id": "RES-0001",
  "team": "researcher",
  "status": "pass",
  "artifacts": [
    "research/notes.md",
    "research/progress.md"
  ],
  "evidence": [
    "Opened https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE and confirmed AGPL-3.0-or-later with a separate license for packages/server",
    "Opened https://raw.githubusercontent.com/laurent22/joplin/dev/packages/server/LICENSE.md and confirmed the Personal Use License (non-commercial only)",
    "Opened https://github.com/laurent22/joplin/releases and confirmed latest v3.7.24 (19 Nov) and pre-release v3.8.4 (26 Nov)",
    "Opened https://joplinapp.org/help/apps/share_notebook and https://joplinapp.org/plans/ and confirmed sharing rules and Teams/Server Business pricing",
    "Opened https://joplinapp.org/help/apps/sync/ and https://joplinapp.org/help/apps/sync/e2ee for sync targets and E2EE details",
    "Opened https://github.com/logseq/logseq and https://github.com/logseq/logseq/releases and confirmed AGPL-3.0, DB beta / RTC alpha, latest 2.0.4 beta (04 Dec 2026)",
    "Opened https://raw.githubusercontent.com/logseq/docs/master/pages/Logseq%20Sync.md and confirmed $5/$15 backer pricing, age-based E2EE, no multi-user sync",
    "Opened https://opencollective.com/logseq/updates and confirmed the 13 Jul 2026 DB beta + RTC announcement",
    "Opened https://github.com/TriliumNext/Trilium and https://github.com/TriliumNext/Trilium/releases and confirmed AGPL-3.0, community handover, v0.108.1 (11 Dec)",
    "Opened https://docs.triliumnotes.org/user-guide/faq and confirmed single-user design and SQLite storage",
    "Opened Trilium protected-notes, sharing and synchronization docs pages for encryption, sharing and sync details",
    "Grep count on research/notes.md: 52 fact rows, 52 with a source URL; 8 unverified items; 24 sources listed"
  ],
  "unverified": [
    "Whether the free self-hosted Joplin Server supports notebook sharing between users",
    "Joplin internal local storage format (SQLite behind Markdown)",
    "Current price/tier required for Logseq DB sync/RTC, and whether RTC data is end-to-end encrypted",
    "Whether any non-beta stable Logseq release exists after the 0.10.x line",
    "Last update date of the Logseq Sync (file graph) doc",
    "Status of Trilium multi-user PR #7441 (seen only on a mirror, not opened on GitHub)",
    "Whether Trilium sync is end-to-end encrypted beyond protected notes",
    "Whether an official Trilium iOS app exists (only a third-party client is mentioned)"
  ],
  "handoff": "writer"
}
```

```json
{
  "task_id": "WRI-0001",
  "team": "writer",
  "status": "needs_review",
  "artifacts": [
    "output/brief.md"
  ],
  "evidence": [
    "Re-read output/brief.md in full: 4 sections (Bottom line, Comparison, Recommendation, Not confirmed), 35 lines, English only",
    "Comparison table has the 7 rows from the brief scope: License, Team collaboration, Sync, E2EE, Platforms, Maturity, Main limitation",
    "Listed citations by hand: 34 bracketed citations covering 39 different fact IDs (J1,J3-J10,J12-J15,J18; L1-L7,L10-L13,L16,L17; T1,T5-T8,T10-T15,T17); all exist in research/notes.md (J1-J18, L1-L17, T1-T17)",
    "Grep: 12 lines in brief.md contain fact-ID citations",
    "Inference facts J18 and T17 (and the T13/T17 one-instance-per-person point) are labelled *(inference)*; Logseq RTC is described as alpha/early-stage [L4, L13]",
    "Not confirmed section has 6 items from the notes' Unverified and Conflicts sections; none is stated as fact elsewhere in the brief"
  ],
  "unverified": [
    "Exact word count: no word-count tool was available; my estimate is about 520-560 words including citation tokens, which may be slightly over the 400-500 target",
    "Whether the brief fits one printed page was not checked by rendering"
  ],
  "handoff": "none"
}
```

The `summary` and `assumptions` fields are left out here for length; they are in the run log.

## Notes on this run

- The writer returned `needs_review` because it had no tool to count words and estimated 520 to 560 against a 400 to 500 target. The control tower kept that caveat in its own verdict (`pass (length unmeasured)`) instead of copying the team's status. Counted afterwards with `wc -w`, the brief is 543 words.
- Earlier demo runs were recorded from a folder where Claude Code did not load this project's `CLAUDE.md`, so they did not test these rules. This run replaced them.
- The facts in the example files are as of the run date and were not re-checked for this README.
