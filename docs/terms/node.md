---
tags: [Reference, Systems, Builds]
defines: [node]
---

# Node

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/node.md)</span>

“The lighting node failed.” Before restarting a machine, find the diagram or tool where someone saw the word. In a graph, a **node** (also called a **vertex**) represents an item. An **edge** represents a connection. In a machine inventory, “node” can simply mean the machine.

| Where you saw it | What to inspect |
| --- | --- |
| A dashboard listing free disk space | [The machine](#a-place-to-run-work) |
| A diagram connecting Cook to Package | [The task and its prerequisites](#a-piece-of-work) |
| A scene tree or visual script | [The object or operation](#part-of-the-game) |

## A place to run work

In [Jenkins](https://www.jenkins.io/doc/book/managing/nodes/), a node is a machine where an [agent](agent.md#build-agent) runs. A node can have several executor slots. In [Kubernetes](https://kubernetes.io/docs/concepts/architecture/nodes/), a node is a physical or virtual machine that runs Pods. Two Pods on the same node can both go away when that machine fails.

Ask which other [jobs](job.md) failed on the same host. If unrelated jobs fail there and succeed elsewhere, compare the machines.

## A piece of work

In [Unreal BuildGraph](https://dev.epicgames.com/documentation/en-us/unreal-engine/buildgraph-for-unreal-engine), a node groups tasks that execute in sequence. Connections between nodes describe [dependencies](../concepts/build-graph.md). A lighting node can run on different machines on successive attempts. If it fails everywhere on the same scene, inspect its inputs and the first failing task.

## Part of the game

- A [Godot scene](https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html) is a tree of nodes. A light can be a child of a moving character. Check the scene hierarchy and which instance you edited.
- In an [Unreal Blueprint](https://dev.epicgames.com/documentation/en-us/unreal-engine/nodes-in-unreal-engine), a node can call a function. Follow the connections to see whether the call ran and which values reached it.

“Lighting failed on Jenkins node 7” names a location. “The lighting node failed on workers 7 and 9” names work that moved. Keep both names in the [report](report.md "Record both the task that failed and the host that ran it.").

[Graph terminology: vertices and edges](https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)) · [Following the critical path](../concepts/critical-path.md)
