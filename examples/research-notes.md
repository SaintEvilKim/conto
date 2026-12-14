# RES-0001: Joplin vs Logseq vs Trilium Notes (small-team view)

Research date: 2026-12-14. Every fact line ends with the URL it came from. Lines marked `[inference]` are my reading, not a source statement. Release dates on GitHub release pages show day/month only; the year 2026 comes from asset timestamps on the same page.

## 1. Joplin

| # | Topic | Fact | Source |
|---|---|---|---|
| J1 | License | Repository code is AGPL-3.0-or-later, except subdirectories with their own LICENSE file; logos/icons are not open source. | https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE |
| J2 | License | `packages/server` (Joplin Server) has its own license file. | https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE |
| J3 | License | Joplin Server is under the "Joplin Server Personal Use License (v.1, 21 December 2021)": personal non-commercial use only; commercial use needs written permission from the licensor. | https://raw.githubusercontent.com/laurent22/joplin/dev/packages/server/LICENSE.md |
| J4 | Maintenance | Latest stable release v3.7.24 (19 Nov 2026); pre-release v3.8.4 (26 Nov 2026). | https://github.com/laurent22/joplin/releases |
| J5 | Platforms | Windows, macOS, Linux, Android, iOS; web clipper for Firefox and Chrome. | https://joplinapp.org/help/ |
| J6 | Platforms | A web app is included in Joplin Cloud Basic, Pro, Pro 100 GB and Teams; the comparison table does not list it for Server Business. | https://joplinapp.org/plans/ |
| J7 | Sync | Sync targets: Joplin Cloud, Nextcloud, S3, WebDAV, Dropbox, OneDrive, local filesystem. | https://joplinapp.org/help/apps/sync/ |
| J8 | Sync | Joplin Server can be self-hosted via Docker; SQLite for testing, PostgreSQL for production; admin can create multiple users. | https://github.com/laurent22/joplin/blob/dev/packages/server/README.md |
| J9 | E2EE | E2EE covers notes, notebooks, tags and attachments; enabled manually; master key protected by a password that cannot be recovered if forgotten. | https://joplinapp.org/help/apps/sync/e2ee |
| J10 | E2EE | Enabling E2EE re-sends all data (slow initial setup); enabling on several devices at once can create multiple keys. | https://joplinapp.org/help/apps/sync/e2ee |
| J11 | Collaboration | Notebook sharing: started from desktop app only; recipients accept the invitation; mobile/CLI users can view and edit shared notebooks but cannot start a share. The help page names Joplin Cloud as the sharing backend. | https://joplinapp.org/help/apps/share_notebook |
| J12 | Collaboration | Default share permission is full read/write/delete; read-only ("Can view") needs the Teams plan. Sharing works with E2EE if both sides have E2EE enabled. | https://joplinapp.org/help/apps/share_notebook |
| J13 | Collaboration / cost | Joplin Cloud Teams: EUR 7.99/user/month (or 80.28/user/year), 50 GB, minimum 2 users, share permissions and multi-user management. Share-a-notebook is not in Basic. | https://joplinapp.org/plans/ |
| J14 | Collaboration / cost | Joplin Server Business (self-hosted, for organisations): EUR 40 / 35 / 30 per user per year for 2-10 / 11-50 / 51+ users. | https://joplinapp.org/plans/ |
| J15 | Collaboration | Server Business features: teams, notebook sharing with edit/view permissions, publishing notes, email-to-note, E2EE; 14-day free trial; PostgreSQL 16.8+ recommended. | https://joplinapp.org/help/apps/joplin_server_business |
| J16 | Data format | Notes are Markdown; offline-first, all data kept on the device. | https://joplinapp.org/help/ |
| J17 | Extensibility | Plugins and themes; users can write their own. | https://joplinapp.org/help/ |
| J18 | Limitation | For a company team, the free self-hosted Joplin Server is not licensed for commercial use (see J3); the paid options are Cloud Teams or Server Business. `[inference from J3, J13, J14]` | https://raw.githubusercontent.com/laurent22/joplin/dev/packages/server/LICENSE.md |

## 2. Logseq

| # | Topic | Fact | Source |
|---|---|---|---|
| L1 | License | AGPL-3.0. | https://github.com/logseq/logseq |
| L2 | Maintenance | Releases page "Latest" is Desktop APP 2.0.4 (Beta Testing), 04 Dec 2026; a nightly build was published 13 Dec 2026. | https://github.com/logseq/logseq/releases |
| L3 | Maintenance | The newest file-based (0.10.x) build shown is 0.10.15 (01 Dec 2026), also labeled "Beta Testing". No non-beta release was shown on the page. | https://github.com/logseq/logseq/releases |
| L4 | Status | README: the DB version is in beta; the new mobile app and RTC (real-time collaboration) are in alpha; "data loss is possible", backups recommended. | https://github.com/logseq/logseq |
| L5 | Status | Open Collective update 13 Jul 2026: "Logseq DB beta and RTC sync are ready for all active monthly backers." | https://opencollective.com/logseq/updates |
| L6 | Status | Native iOS app testing announced 20 Oct 2026; native Android testing announced 4 Nov 2026. | https://opencollective.com/logseq/updates |
| L7 | Platforms | Desktop app, web app (app.logseq.com), mobile apps; Docker web-app guide. | https://github.com/logseq/logseq |
| L8 | Data format | Core app works on Markdown and Org-mode files; DB graphs are a newer storage model with SQLite backups mentioned. | https://github.com/logseq/logseq |
| L9 | Data format | 2.0.3 release notes mention importing a file graph or plain Markdown folder into a DB graph. | https://github.com/logseq/logseq/releases |
| L10 | Sync (file graphs) | Logseq Sync: paid feature for active Open Collective contributors at $5 or $15/month; BETA; Desktop, Android, iOS (not Web); up to 10 graphs; opt-in per graph. | https://raw.githubusercontent.com/logseq/docs/master/pages/Logseq%20Sync.md |
| L11 | E2EE (file graphs) | Logseq Sync graphs are end-to-end encrypted with a per-graph password using age; file contents, names and paths encrypted; data stored on AWS. | https://raw.githubusercontent.com/logseq/docs/master/pages/Logseq%20Sync.md |
| L12 | Collaboration (file graphs) | Logseq Sync does not support syncing with other users. | https://raw.githubusercontent.com/logseq/docs/master/pages/Logseq%20Sync.md |
| L13 | Collaboration (DB) | RTC can sync DB graphs across devices or for collaboration; alpha per README, released to active monthly backers per the Jul 2026 update. | https://github.com/logseq/logseq |
| L14 | E2EE (DB) | 2.0.4 notes mention saving passwords for "encrypted graphs" in the OS keychain. | https://github.com/logseq/logseq/releases |
| L15 | Extensibility | Plugin API (docs at plugins-doc.logseq.com) plus plugin and theme ecosystem. | https://github.com/logseq/logseq |
| L16 | Limitation | Self-hosted sync for the DB version: community members said in Dec 2025 that none exists and open-sourcing the sync server was "still very tentative" (no team member posted). | https://discuss.logseq.com/t/seflhosted-logseq-db-synching/34537 |
| L17 | Limitation | For a small team, multi-user collaboration depends on the beta/alpha DB version plus paid backer access; the stable-ish file version has no multi-user sync. `[inference from L4, L5, L12, L13]` | https://github.com/logseq/logseq |

## 3. Trilium Notes (TriliumNext)

| # | Topic | Fact | Source |
|---|---|---|---|
| T1 | License | AGPL-3.0 (version 3 or later); copyright "zadam, Elian Doran, and other contributors". | https://github.com/TriliumNext/Trilium |
| T2 | Original vs fork | zadam created Trilium and handed the project over to the community; TriliumNext opens existing zadam data and upgrades the database on first start. | https://github.com/TriliumNext/Trilium |
| T3 | Original vs fork | Versions up to v0.90.4 can sync with zadam's last release v0.63.7; later versions cannot. | https://github.com/TriliumNext/Trilium |
| T4 | Original vs fork | Opening github.com/zadam/trilium showed the same README content and commit count (46,065) as TriliumNext/Trilium, i.e. it appears to resolve to the community repo. `[inference]` | https://github.com/zadam/trilium |
| T5 | Maintenance | Latest release v0.108.1 (11 Dec 2026); v0.108.0 (29 Nov 2026); nightly builds also offered. | https://github.com/TriliumNext/Trilium/releases |
| T6 | Platforms | Desktop: Windows, macOS, Linux; self-hosted server (incl. Docker); official Android app; mobile web interface; third-party iOS/Android client (Trinote); web access via server (latest Chrome/Firefox). | https://github.com/TriliumNext/Trilium |
| T7 | Sync | Offline-first clients sync with a central sync server (star topology); two desktops can also sync directly. | https://docs.triliumnotes.org/user-guide/setup/synchronization |
| T8 | Sync | Only a sync/web server is supported; Dropbox, Google Drive, OneDrive are unsuitable and can corrupt the database. | https://docs.triliumnotes.org/user-guide/faq |
| T9 | Data format | Notes are stored in an SQLite database, not flat files. | https://docs.triliumnotes.org/user-guide/faq |
| T10 | Encryption | Per-note "protected notes": AES-128-CBC, key derived with scrypt; titles, content, images and attachments encrypted; note structure, metadata and attributes are not. | https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes |
| T11 | Encryption | Unprotected notes are stored unencrypted in backups and on the sync server. | https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes |
| T12 | Collaboration | FAQ: designed for a single user; maintainer resists multi-user because scripting would become an XSS hole. | https://docs.triliumnotes.org/user-guide/faq |
| T13 | Collaboration | Workaround in FAQ: run separate processes with separate data directories and ports. | https://docs.triliumnotes.org/user-guide/faq |
| T14 | Sharing | Server can publish notes (and subtrees) as public read-only pages; optional login via `#shareCredentials`; protected notes cannot be shared; several note types unsupported. | https://docs.triliumnotes.org/user-guide/advanced-usage/sharing |
| T15 | Extensibility | Scripting, REST API (ETAPI), MCP server, user themes, third-party scripts/plugins list. | https://github.com/TriliumNext/Trilium |
| T16 | Auth | OpenID and TOTP login mentioned. | https://github.com/TriliumNext/Trilium |
| T17 | Limitation | No shared editing between team members; team use means either one shared login or one instance per person plus read-only sharing. `[inference from T12-T14]` | https://docs.triliumnotes.org/user-guide/faq |

## Conflicts between sources

- Logseq RTC status: README says RTC is "alpha" (https://github.com/logseq/logseq); Open Collective (13 Jul 2026) says DB beta and RTC sync are "ready for all active monthly backers" (https://opencollective.com/logseq/updates). I trust both as describing access (backers) vs maturity (alpha); README is the more conservative statement and I would present RTC as early-stage.
- Logseq Sync pricing for DB/RTC: the file-sync doc says $5 or $15/month backers; a search summary cited third-party sites (Kompozy, Pangea) with conflicting "paid invite-only" vs "free during testing". I did not open those pages and do not rely on them.
- Joplin Server Business web app: plans page table omits it for Server Business; a third-party review (not opened) reportedly says the same. Treat as "not listed", not "confirmed absent".

## Unverified

- Joplin: whether the free self-hosted Joplin Server supports notebook sharing between users (README did not say; help page names only Joplin Cloud).
- Joplin: internal local storage format (SQLite database behind Markdown notes) - not confirmed on an opened page.
- Logseq: exact price/tier currently required for DB sync/RTC; whether RTC data is end-to-end encrypted (only "encrypted graphs" keychain note seen).
- Logseq: whether any non-beta stable release exists after the 0.10.x line (releases page only showed beta-labeled builds).
- Logseq: date of the last file-graph Logseq Sync doc update.
- Trilium: status of multi-user PR #7441 (seen only on a mirror in search results, not opened on GitHub).
- Trilium: whether sync traffic/storage is end-to-end encrypted beyond protected notes.
- Trilium: official iOS app (none mentioned; only third-party client).

## Sources

- https://github.com/laurent22/joplin
- https://github.com/laurent22/joplin/releases
- https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE
- https://raw.githubusercontent.com/laurent22/joplin/dev/packages/server/LICENSE.md
- https://github.com/laurent22/joplin/blob/dev/packages/server/README.md
- https://joplinapp.org/help/
- https://joplinapp.org/help/apps/sync/
- https://joplinapp.org/help/apps/sync/e2ee
- https://joplinapp.org/help/apps/share_notebook
- https://joplinapp.org/help/apps/joplin_server_business
- https://joplinapp.org/plans/
- https://github.com/logseq/logseq
- https://github.com/logseq/logseq/releases
- https://raw.githubusercontent.com/logseq/docs/master/pages/Logseq%20Sync.md
- https://opencollective.com/logseq/updates
- https://discuss.logseq.com/t/seflhosted-logseq-db-synching/34537
- https://discuss.logseq.com/t/logseq-db-changelog/30013
- https://github.com/TriliumNext/Trilium
- https://github.com/TriliumNext/Trilium/releases
- https://github.com/zadam/trilium
- https://docs.triliumnotes.org/user-guide/faq
- https://docs.triliumnotes.org/user-guide/setup/synchronization
- https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes
- https://docs.triliumnotes.org/user-guide/advanced-usage/sharing
