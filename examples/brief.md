# Joplin vs Logseq vs Trilium Notes for a 3-10 person research-and-writing team

*Based on research notes dated 2026-12-14. [inference] marks interpretation, not documented fact.*

## Bottom line

**Choose Joplin with Joplin Cloud sharing for now.** It is the only one of the three with documented, non-beta shared notebooks. The researcher shares a notebook, the writer accepts it on their next sync, and changes are visible to everyone with access [3]. Trade-offs: sharing works through sync, not real-time co-editing [3]. Backlinks need third-party plugins. The docs do not say whether clipped notes keep their source URL [14], so the researcher should paste the source link into every note.

**Logseq** has the best model for linking facts to sources (typed Url properties, backlinks) and real-time collaboration [5]. However, that is only in the DB version, which is beta, with real-time collaboration in alpha and a "data loss is possible" warning [6]. Revisit it once it is stable. **Trilium** is single-user by design [9]. It suits one researcher's private archive, not a shared team workspace.

## Comparison

| | Joplin | Logseq | Trilium |
|---|---|---|---|
| License | AGPL-3.0-or-later [15]; Joplin Server: personal non-commercial use only without written permission [1] | AGPL-3.0 [6] | AGPL-3.0 [8] |
| Maintenance | Active; v3.7.24 (19 Nov 2026) [2] | DB version beta (2.0.4, 4 Dec 2026) [16]; OG line gets fixes only [7] | Very active; v0.108.1 (11 Dec 2026) [10] |
| Team collaboration | Shared notebooks via Joplin Cloud; no real-time co-editing [3] | Real-time collaboration via paid, invite-gated Sync (DB graphs) [5][7] | Single-user; multi-user PR closed unmerged [9][11] |
| Sync / encryption | Cloud, Nextcloud, S3, WebDAV, Dropbox, OneDrive; E2EE [4] | E2EE Sync, self-hostable [5][7] | Self-hosted server required; per-note encryption, metadata not encrypted [12] |
| Source tracking | Web clipper, desktop app must run [14]; backlinks via third-party plugins only | Url property, backlinks; no official clipper found [5] | Official clipper (`#pageUrl` on PDFs); automatic backlinks [13] |

## Risks and unverified items

- **Joplin, unverified:** whether self-hosted Joplin Server supports notebook sharing. The sharing page mentions only Joplin Cloud, and the server help page returned 404 [3]. Cloud Teams pricing and seat limits were not checked.
- **Joplin, conflicting docs:** the Teams plan lists "Can view" and "Can view and edit", but the FAQ says recipients have full read/write/delete access [3].
- **Joplin, licensing:** the Server license bars commercial use without written permission. This matters for a company team [1] [inference].
- **Logseq, unverified:** Sync pricing beyond "$15/month sponsors", seat limits, whether self-hosted sync is free, and any role model (for example read-only users) [7].
- **Logseq:** DB-graph Markdown export drops properties and timestamps [5].
- **Trilium:** a team would have to share one login [inference]. Desktop and server versions must be upgraded together [8]. Encryption cipher is unclear (AES-128 in the user guide vs AES-256 reportedly in the unopened developer doc) [12].

## Sources

1. https://github.com/laurent22/joplin/blob/dev/packages/server/LICENSE.md
2. https://github.com/laurent22/joplin/releases
3. https://joplinapp.org/help/apps/share_notebook
4. https://joplinapp.org/help/apps/sync
5. https://raw.githubusercontent.com/logseq/docs/master/db-version.md
6. https://github.com/logseq/logseq
7. https://logseq.io/p/e3YDyX5AYr
8. https://github.com/TriliumNext/Trilium
9. https://docs.triliumnotes.org/user-guide/faq
10. https://github.com/TriliumNext/Trilium/releases
11. https://github.com/TriliumNext/Trilium/pull/7441
12. https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes
13. https://docs.triliumnotes.org/user-guide/setup/web-clipper
14. https://joplinapp.org/help/apps/clipper
15. https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE
16. https://github.com/logseq/logseq/releases
