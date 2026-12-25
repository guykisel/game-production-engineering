---
tags: [Explainer, Workspaces, Capacity]
defines: [P4 Proxy, commit–edge]
---

# Perforce topology and production workloads

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/perforce.md)</span>

Yesterday’s sync was fast. This morning everyone needs the new editor archive. A small metadata request and a multi-gigabyte file transfer both appear to users as “waiting for Perforce.”

A [P4 Proxy](https://help.perforce.com/helix-core/server-apps/p4sag/current/Content/P4SAG/chapter.proxy.html) caches file revisions. When several people behind the same proxy request the same revision, later requests can reuse the cached bytes. The first request for a new revision may still cross the slower link.

A [commit–edge deployment](https://help.perforce.com/helix-core/server-apps/p4sag/current/Content/P4SAG/commit-edge.html) distributes server work. An edge can handle workspace operations near users while submitted changes are coordinated through the commit server. A proxy and an edge solve different problems.

Compare three tasks at each location: opening an existing workspace, syncing a newly published editor and populating a clean worker. Separate server response time, file transfer and local unpacking. A [faster transfer](../terms/io.md) won’t fix a slow unpack.

[Perforce sync and missing local files](../terms/p4-sync.md) · [P4 CI workspace types](p4-clients.md) · [Game version control](version-control.md) · [Toolchains](toolchains.md) · [Cold workers](../elastic.md)

<!-- AUTHOR NOTES: Differentiate metadata and file transfer, cold and warm requests. Avoid prescribing a layout from headcount. -->
