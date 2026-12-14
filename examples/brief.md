# Joplin vs Logseq vs Trilium Notes: brief for a small team

Date: 2026-12-14. Bracketed IDs refer to `research/notes.md`, where each ID carries its source URL. Items marked *(inference)* are the researcher's reading, not a source statement.

## Bottom line

Of the three, only Joplin offers notebook sharing with edit/view permissions in a stable release, but team use is paid [J4, J13, J15]. Logseq collaboration exists only as early-stage (alpha) RTC [L4, L13]. Trilium is designed for a single user [T12].

## Comparison

| | Joplin | Logseq | Trilium Notes |
|---|---|---|---|
| License | AGPL-3.0+; Joplin Server under a personal, non-commercial license [J1, J3] | AGPL-3.0 [L1] | AGPL-3.0+ [T1] |
| Team collaboration | Shared notebooks with permissions via Cloud Teams (EUR 7.99/user/month) or Server Business (EUR 30-40/user/year) [J12-J15] | File-graph Sync is single-user [L12]; DB-graph RTC is alpha, for active backers [L4, L5, L13] | Single-user by design; read-only public publishing only [T12, T14] |
| Sync | Joplin Cloud, Nextcloud, S3, WebDAV, Dropbox, OneDrive, local; self-hostable server [J7, J8] | Paid beta Logseq Sync ($5/$15 backers) [L10]; no self-hosted DB sync per community posts [L16] | Own sync server only; cloud folders can corrupt the database [T7, T8] |
| E2EE | Notes, notebooks, tags, attachments; opt-in; password unrecoverable [J9] | Sync graphs encrypted with a per-graph password [L11] | Per-note "protected notes" only; other notes unencrypted on the sync server [T10, T11] |
| Platforms | Windows, macOS, Linux, Android, iOS; web app on Cloud plans [J5, J6] | Desktop, web, mobile; native mobile apps in testing [L6, L7] | Windows, macOS, Linux, server/web, Android; iOS via third-party client [T6] |
| Maturity | Stable v3.7.24, 19 Nov 2026 [J4] | Only beta-labeled builds shown; latest 2.0.4 beta, 4 Dec 2026 [L2, L3] | v0.108.1, 11 Dec 2026 [T5] |
| Main limitation | Free self-hosted server not licensed for commercial use *(inference)* [J18] | "Data loss is possible" in DB/RTC; backups advised [L4] | No shared editing between members *(inference)* [T17] |

## Recommendation

- **Company team needing shared notebooks: Joplin.** Use Cloud Teams for hosted service with read-only permissions (minimum 2 users) [J12, J13], or Server Business to self-host (14-day trial, PostgreSQL recommended) [J14, J15]. Budget for licenses: the free server does not cover commercial use *(inference)* [J18]. Plan E2EE rollout, since enabling it on several devices at once can create multiple keys [J10].
- **Solo-style knowledge base: Trilium.** Actively released [T5], scriptable with a REST API [T15], and able to publish read-only pages to colleagues [T14]. Each person needs a separate instance *(inference)* [T13, T17].
- **Outliner/graph notes, pilot only: Logseq.** Treat RTC as early-stage; keep backups and do not make it the team's only store [L4, L13, L17].

## Not confirmed

- Whether the free self-hosted Joplin Server supports notebook sharing between users.
- Whether Joplin Server Business includes a web app (not listed on the plans page; not confirmed absent) [J6].
- Current price/tier required for Logseq DB sync/RTC, and whether RTC data is end-to-end encrypted.
- Whether Logseq has any non-beta release after the 0.10.x line.
- Whether Trilium sync traffic/storage is encrypted beyond protected notes.
- Status of Trilium multi-user work (PR #7441); whether an official Trilium iOS app exists.
