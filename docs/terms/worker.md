---
tags: [Reference, Capacity, Workspaces]
defines: [worker, workers, build worker, build workers, executor, Jenkins agent, runner, persistent worker, workspace, workspaces, working tree, client workspace]
---

# Workers and workspaces

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/worker.md)</span>

A worker runs the [job](job.md "One worker may run a replacement attempt for a job that started elsewhere."). A workspace contains the files the job uses. Multiple workers can share storage, and one worker can handle multiple workspaces.

## What runs the work?

In this guide, a **build worker** is the execution environment a build job gets. When counting capacity, say what you counted:

- [Jenkins](https://www.jenkins.io/doc/book/managing/nodes/) calls a place to run work a **[node](node.md#a-place-to-run-work "In Jenkins this is the machine. It can have several execution slots.")**. An **agent** connects it to the controller. A node can have several **executors**, each a slot for work. Adding slots doesn’t add RAM.
- A [GitHub-hosted runner](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners) generally gives a job a new virtual machine. The single-CPU option runs in a container on a shared VM. A runner count isn’t a physical machine count.
- A [Bazel persistent worker](https://bazel.build/remote/persistent) is a long-lived **process** that can handle multiple requests. Restarting that worker needn’t restart the machine.

For a capacity question, count [eligible slots](../game/build-farms.md) and check which resources they share. For a problem that disappears on restart, find out which process actually stopped.

## Which agent stopped?

If Jenkins reports an agent offline, check the connection between its node and controller. If the job is still streaming frames and only the guard on the bridge has stopped, check the character’s route. [Other meanings of agent](agent.md "A build connection, coding assistant, character controller and telemetry collector can all be called agents.") include software that requested the job or reported its results.

## Where does the work happen?

We use **workspace** for the files and directories a job or person works in. The tool may be talking about something else:

- A [Git working tree](https://git-scm.com/docs/git-worktree) has checked-out files. Several working trees can share a repository.
- A [P4 client workspace](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html) includes a named mapping from depot paths to local files. An empty directory doesn’t tell you what the server thinks that client has [already synced](../game/p4-clients.md).
- A [VS Code workspace](https://code.visualstudio.com/docs/editing/workspaces/workspaces) can span multiple folders. Opening a different workspace can change settings without changing a single source file.

Suppose two builds use separate checkouts but both write to `D:/Staging/Game`. Which job’s textures end up in the package? Give each job a distinct staging path and check the package contents. Buying another machine might hide the collision without fixing the path assumption.

[Clean builds, fresh workers and cold caches](clean.md) · [Game workspaces](../game/workspaces.md) · [Concurrent CI jobs](../game/ci-workspaces.md)
