# Note-taking apps for a small team (3-10): Joplin, Logseq, Trilium

Research date: 2026-12-14. GitHub release pages show day and month only. Years come from asset timestamps or post dates, as noted. `[inference]` marks my own interpretation.

## Joplin

- **License:** The code is AGPL-3.0-or-later. Subfolders with their own LICENSE are excepted. The "Joplin" name is an EU trademark, and the logos are all rights reserved. https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE
- **Joplin Server license:** "JOPLIN SERVER PERSONAL USE LICENSE" v1 (2021-12-21). "Personal non-commercial purposes only" unless the licensor authorises otherwise in writing. Commercial use needs prior written authorisation. https://github.com/laurent22/joplin/blob/dev/packages/server/LICENSE.md
- **Maintenance:** Latest stable is v3.7.24 (19 Nov 2026). Pre-release is v3.8.4 (26 Nov). Earlier releases: v3.7.22 (28 Oct) and v3.7.21 (25 Sep). Actively maintained. https://github.com/laurent22/joplin/releases
- **Collaboration:** Notebook sharing is documented for Joplin Cloud. Recipients accept the share on their next sync, and changes are visible to everyone with access. https://joplinapp.org/help/apps/share_notebook
- **Permissions:** The Joplin Cloud Teams plan offers "Can view" and "Can view and edit". The FAQ on the same page says recipients currently have full read/write/delete access. These two statements conflict. https://joplinapp.org/help/apps/share_notebook
- **Sharing limits:** Mobile and CLI users can edit shared notebooks but cannot start a share. https://joplinapp.org/help/apps/share_notebook
- **Real-time editing:** Not documented. Sharing works through sync. https://joplinapp.org/help/apps/share_notebook
- **Self-hosting:** Joplin Server runs on Docker, uses SQLite by default or PostgreSQL, and has an admin Users page for creating accounts. https://github.com/laurent22/joplin/blob/dev/packages/server/README.md
- **Sync targets:** Joplin Cloud, Nextcloud, S3, WebDAV, Dropbox, OneDrive, and the local filesystem. https://joplinapp.org/help/apps/sync
- **E2EE:** Sync supports end-to-end encryption. https://joplinapp.org/help/ (links to https://joplinapp.org/help/apps/sync/e2ee, which I did not open)
- **E2EE with sharing:** Both parties must enable E2EE. Desktop v3.7.23+ adds a "Verify public key" button for shares. https://joplinapp.org/help/apps/share_notebook
- **Data model:** Notes are Markdown, organised in notebooks with tags. https://github.com/laurent22/joplin
- **Import:** ENEX (Evernote), Markdown files or folders, and OneNote zip. https://joplinapp.org/help/apps/import_export
- **Export:** JEX (keeps tags and timestamps), RAW, HTML, and PDF. https://joplinapp.org/help/apps/import_export
- **Web clipper:** Saves web pages and screenshots from Firefox and Chrome. The Joplin desktop app must be running. https://joplinapp.org/help/apps/clipper
- **Source URL on clips:** The clipper docs do not say whether the source URL is saved with the note. https://joplinapp.org/help/apps/clipper
- **Backlinks:** No built-in backlinks were found in the docs I read. Third-party plugins exist, such as Backlinks Navigator and Easy Backlinks. https://joplinapp.org/plugins/plugin/com.bwat47.joplin-backlinks-navigator/ , https://joplinapp.org/plugins/plugin/com.tuibyte.EasyBacklinks/
- **Platforms:** Windows, Linux, macOS, Android, and iOS. https://github.com/laurent22/joplin
- **Risks for team use:**
  - Sharing depends on Joplin Cloud. The docs I read do not cover sharing on self-hosted Joplin Server.
  - The Server license bars commercial use without written permission. This matters for a company team. [inference]
  - There is no real-time co-editing.

## Logseq

- **License:** AGPL-3.0. https://github.com/logseq/logseq
- **Project split (24 Apr 2026):**
  - The project split into "Logseq OG", for file-based Markdown graphs, and "Logseq", for database graphs. The DB version is the main product going forward.
  - OG gets maintenance (security fixes, Electron upgrades) but no new features.
  - There is no forced migration.
  - https://logseq.io/p/e3YDyX5AYr
- **Maintenance:** The DB version is still beta.
  - Latest release is "Desktop APP 2.0.4 (Beta Testing)" (4 Dec 2026). Earlier: 2.0.3 (3 Dec), 2.0.2 (7 Oct), and 2.0.1, the first 2.0 beta (13 Jul).
  - Nightly builds continue, for example 20261213.
  - https://github.com/logseq/logseq/releases
- **OG line:** The latest file-based release I saw is Beta 0.10.15, dated "Dec 1st, 2025" in its title. https://github.com/logseq/logseq/releases/tag/0.10.15
- **Stability warning:** The README says the DB version is beta and the new mobile app and RTC are alpha. It warns that "data loss is possible" and recommends regular SQLite backups. https://github.com/logseq/logseq
- **Collaboration:** For DB graphs, Logseq Sync supports real-time collaboration between users. https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- **Paid and self-hostable:** Sync is a paid feature (sponsor or backer tiers) and can be self-hosted. https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- **Sync invites:** The April 2026 post says new Sync invites went to Open Collective sponsors at $15/month. https://logseq.io/p/e3YDyX5AYr
- **Access tokens:** 2.0.4 adds graph-scoped access tokens for self-hosted graphs. https://github.com/logseq/logseq/releases/tag/2.0.4
- **Permission model:** I found no documented roles (for example read-only users) for synced graphs. See Gaps.
- **E2EE:** Sync is end-to-end encrypted with a user-set encryption password, and data is encrypted on the device. https://logseq.io/p/e3YDyX5AYr , https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- **File-graph sync:** Not covered by Logseq Sync for DB graphs. Community posts mention Git, Syncthing, or cloud folders. This is a community source only. https://discuss.logseq.com/t/seflhosted-logseq-db-synching/34537 (not opened)
- **Data model:** Logseq is an outliner where pages and blocks are "nodes" referenced with `[[ ]]`.
  - The OG version supports Markdown and Org-mode files. https://github.com/logseq/logseq
  - DB graphs are SQLite. They have typed properties (Text, Number, Date, Url, Node, and more) and tags that act as classes with inherited properties. https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- **Import/export:**
  - Export: SQLite, SQLite+assets zip, EDN, Markdown, and public pages.
  - Import: SQLite, EDN, and file graph to DB graph.
  - Markdown export drops block properties and timestamps, so it is not a full backup.
  - https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- **Citations:** Nodes show linked and unlinked references (backlinks). A typed Url property and Node properties can hold sources. https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- **Web clipper:** No official web clipper was found. See Gaps.
- **Platforms:**
  - Desktop (Electron) and a web version at app.logseq.com. https://github.com/logseq/logseq
  - The DB mobile app is invite-only on iOS, and Android is not yet open for alpha. https://raw.githubusercontent.com/logseq/docs/master/db-version.md
  - The April post says both products will come to iOS and Android. https://logseq.io/p/e3YDyX5AYr
- **Risks for team use:**
  - The DB version is beta and RTC and mobile are alpha, with data-loss warnings.
  - Sync and collaboration are paid or invite-gated.
  - The product split means choosing between OG (no new features) and DB (beta).
  - DB-graph Markdown export is lossy.

## Trilium Notes (TriliumNext)

- **License:** AGPL-3.0. The repo copyright reads "2017-2026 zadam, Elian Doran, and other contributors". https://github.com/zadam/trilium
- **Repo status:**
  - Development is at TriliumNext/Trilium, with lead developer Elian Doran (eliandoran). https://github.com/TriliumNext/Trilium/releases
  - Opening https://github.com/zadam/trilium returns the TriliumNext README and content, not an archived original repo. `[inference]` The original repo now redirects to the TriliumNext repo.
  - Only a search snippet, not a page I opened, says the repo was transferred and the project would regain the name "Trilium". See Gaps.
- **Maintenance:** Latest release is v0.108.1 (11 Dec 2026), a maintenance release with two security fixes for shared notes and safe import. Earlier: v0.108.0 (29 Nov, first stable Android release), v0.107.0 (8 Nov, sync protocol bump), and v0.106.1 (23 Oct, security). Very active. https://github.com/TriliumNext/Trilium/releases
- **Migrating from zadam:** Versions up to v0.90.4 can sync with zadam's last release, v0.63.7. Later versions cannot, so upgrade the desktop app and server together. https://github.com/TriliumNext/Trilium
- **Collaboration:** Trilium is single-user. The FAQ says multi-user collaboration has been requested but is being resisted, and that "the assumption that only single person has access to the app simplifies many things". https://docs.triliumnotes.org/user-guide/faq
- **Multi-user attempt:** Community PR #7441 ("add multi-user support": roles, permissions, sync filtering) was closed unmerged on 17 Nov 2025. https://github.com/TriliumNext/Trilium/pull/7441
- **Publishing:** Notes can be published read-only to the public internet. https://github.com/TriliumNext/Trilium
- **Login:** Supports OpenID and TOTP. https://github.com/TriliumNext/Trilium
- **Sync:** Requires a self-hosted sync/web server, which can run on Docker. General cloud-folder sync is not supported. https://docs.triliumnotes.org/user-guide/faq , https://github.com/TriliumNext/Trilium
- **Hosted options:** Third-party hosting services exist. https://github.com/TriliumNext/Trilium
- **Encryption:** Protected notes encrypt the title, content, images, and attachments. The tree structure, metadata, and attributes are not encrypted. https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes
- **Encryption details:**
  - Uses AES-128-CBC with scrypt key stretching. https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes
  - A developer security page reportedly names AES-256-CBC. I did not open it, so I trust the user-guide page I read. https://docs.triliumnotes.org/developer-guide/architecture/security
  - This is per-note encryption, not whole-database E2EE. [inference]
- **Data model:**
  - A deep hierarchical tree where one note can be cloned into several places.
  - Note types: WYSIWYG text, code, Markdown, canvas, mind map, relation map, and others.
  - Collections can show notes as a table, Kanban board, calendar, and more.
  - https://github.com/TriliumNext/Trilium , https://raw.githubusercontent.com/TriliumNext/Trilium/main/README.md
- **Attributes:**
  - Labels (`#`) hold searchable metadata. Relations (`~`) point to other notes.
  - Inheritable attributes apply to child notes.
  - Promoted attributes act as form fields.
  - https://docs.triliumnotes.org/user-guide/advanced-usage/attributes
- **Import/export:** Imports from OneNote, Notion, Evernote, Google Keep, Obsidian, and more. Supports Markdown import/export and print or PDF export. https://github.com/TriliumNext/Trilium
- **Web clipper:** Officially supports Firefox (Manifest v2) and Chrome (Manifest v3). It saves selections, whole pages, screenshots, PDFs, bookmarks, and tab link lists. https://docs.triliumnotes.org/user-guide/setup/web-clipper
- **Clipper source URL:** PDFs store the source in a `#pageUrl` label. The page does not say this for page or screenshot clips. https://docs.triliumnotes.org/user-guide/setup/web-clipper
- **Backlinks:** Maintained automatically and read-only. They include internal links and user relations such as `~author`, with excerpts for about the first 50 sources. https://docs.triliumnotes.org/user-guide/note-types/text/links/backlinks
- **Platforms:**
  - Desktop for Windows, macOS, and Linux.
  - A self-hosted server with a browser UI.
  - An official Android app (first stable release in v0.108.0).
  - Other devices use the mobile web interface. iOS is third-party only (Trinote).
  - https://github.com/TriliumNext/Trilium , https://github.com/TriliumNext/Trilium/releases
- **Risks for team use:**
  - No multi-user accounts or permissions. A team would have to share one login. [inference]
  - Sync needs a self-hosted server, and the desktop app and server versions must match.
  - Frequent releases include sync-protocol bumps, so every client must upgrade together.
  - The README positions Trilium as a tool for "personal knowledge bases".

## Gaps/unverified

- Joplin: whether self-hosted Joplin Server (not Cloud) supports notebook sharing. The share_notebook page mentions only Joplin Cloud, and https://joplinapp.org/help/apps/sync/server/ returned 404.
- Joplin: Cloud Teams pricing and seat limits (not checked). Whether clipped notes store the source URL (not documented on the page I read).
- Joplin: an official web app (not found in the sources I read).
- Logseq: Sync pricing beyond "$15/month sponsors", seat limits, and whether self-hosted sync is free.
- Logseq: details of the permission or role model for shared graphs.
- Logseq: an official web clipper (none found).
- Logseq: whether two-way Markdown and DB sync has shipped. The only source is a 16 May 2026 forum post saying it was in development, which I did not open.
- Logseq: exact current Android availability of the DB app. The docs and the April post differ in tense.
- Trilium: the exact date and wording of zadam's repo transfer and of the "regain the Trilium name" rename. This comes only from search snippets.
- Trilium: whether multi-user is on any current roadmap after PR #7441 was closed.
- Trilium: the cipher discrepancy (AES-128 in the user guide vs AES-256 reportedly in the developer doc, which I did not open).
- Year attribution for releases older than the most recent ones is inferred from GitHub display order and asset timestamps.

## Sources

- https://github.com/laurent22/joplin/releases
- https://github.com/laurent22/joplin
- https://raw.githubusercontent.com/laurent22/joplin/dev/LICENSE
- https://github.com/laurent22/joplin/blob/dev/packages/server/LICENSE.md
- https://github.com/laurent22/joplin/blob/dev/packages/server/README.md
- https://joplinapp.org/help/
- https://joplinapp.org/help/apps/sync
- https://joplinapp.org/help/apps/share_notebook
- https://joplinapp.org/help/apps/import_export
- https://joplinapp.org/help/apps/clipper
- https://github.com/logseq/logseq
- https://github.com/logseq/logseq/releases
- https://github.com/logseq/logseq/releases/tag/2.0.4
- https://github.com/logseq/logseq/releases/tag/2.0.1
- https://github.com/logseq/logseq/releases/tag/0.10.15
- https://logseq.io/p/e3YDyX5AYr
- https://raw.githubusercontent.com/logseq/docs/master/db-version.md
- https://github.com/TriliumNext/Trilium
- https://github.com/TriliumNext/Trilium/releases
- https://raw.githubusercontent.com/TriliumNext/Trilium/main/README.md
- https://github.com/zadam/trilium
- https://github.com/TriliumNext/Trilium/pull/7441
- https://docs.triliumnotes.org/user-guide/faq
- https://docs.triliumnotes.org/user-guide/advanced-usage/attributes
- https://docs.triliumnotes.org/user-guide/concepts/notes/protected-notes
- https://docs.triliumnotes.org/user-guide/setup/web-clipper
- https://docs.triliumnotes.org/user-guide/note-types/text/links/backlinks
