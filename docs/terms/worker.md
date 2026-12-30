---
tags: [Reference, Capacity, Workspaces]
defines: [worker, workers, build worker, build workers, executor, Jenkins agent, runner, persistent worker, workspace, workspaces, working tree, client workspace]
---

# Workers and workspaces

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/worker.md)</span>

A worker runs the job. A workspace contains the files the job uses. Multiple workers can share storage, and one worker can handle multiple workspaces.

## What runs the work?

In this guide, a **build worker** is the execution environment a build job gets. When counting capacity, say what you counted:

- [Jenkins](https://www.jenkins.io/doc/book/managing/nodes/) calls a place to run work a **node**. An **agent** connects it to the controller. A node can have several **executors**, each a slot for work. Adding slots doesn’t add RAM.
- A [GitHub-hosted runner](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners) generally gives a job a new virtual machine. The single-CPU option runs in a container on a shared VM. A runner count isn’t a physical machine count.
- A [Bazel persistent worker](https://bazel.build/remote/persistent) is a long-lived **process** that can handle multiple requests. Restarting that worker needn’t restart the machine.

For a capacity question, count [eligible slots](../game/build-farms.md) and check which resources they share. For a problem that disappears on restart, find out which process actually stopped.

## Which agent stopped?

Imagine a coding assistant asks Jenkins to run a game test. A guard in the game should walk across a bridge. The report says “agent stopped.”

- The [AI assistant](../agent-feedback.md) may have stopped waiting after submitting the request. Check the job history before submitting another copy.
- The [Jenkins agent](https://www.jenkins.io/doc/book/managing/nodes/) may have disconnected. Look for the last step the controller heard from. Loss of contact alone doesn’t establish what happened inside the game.
- A character using [Unity’s NavMesh Agent](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshAgent.html) might have stopped at the bridge. If the game is still updating, check the character’s destination and route.

“Job 18 is still streaming frames. The guard stops at the first plank” gives the next person a place to look without restarting a worker.

## Where does the work happen?

We use **workspace** for the files and directories a job or person works in. The tool may be talking about something else:

- A [Git working tree](https://git-scm.com/docs/git-worktree) has checked-out files. Several working trees can share a repository.
- A [P4 client workspace](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html) includes a named mapping from depot paths to local files. An empty directory doesn’t tell you what the server thinks that client has [already synced](../game/p4-clients.md).
- A [VS Code workspace](https://code.visualstudio.com/docs/editing/workspaces/workspaces) can span multiple folders. Opening a different workspace can change settings without changing a single source file.

Suppose two builds use separate checkouts but both write to `D:/Staging/Game`. Which job’s textures end up in the package? Give each job a distinct staging path and check the package contents. Buying another machine might hide the collision without fixing the path assumption.

[Clean builds, fresh workers and cold caches](clean.md) · [Game workspaces](../game/workspaces.md) · [Concurrent CI jobs](../game/ci-workspaces.md)
