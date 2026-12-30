---
tags: [Reference, AI, Builds, Operations]
defines: [agent, agents, build agent, AI agent, navigation agent, telemetry agent]
---

# Agent

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/agent.md)</span>

“The agent stopped.” Where did you see that message? A single game test can involve several agents. Only one of them might be a character on screen.

| If you were looking at… | Start here |
| --- | --- |
| A job waiting to run or a machine marked offline | [Build agent](#build-agent) |
| A chat, code review or automated investigation | [Coding or investigation agent](#coding-or-investigation-agent) |
| A character stuck at a doorway | [Navigation agent](#navigation-agent) |
| Observations, actions or rewards in a simulation | [Learning agent](#learning-agent) |
| A gap in logs or metrics | [Telemetry agent](#telemetry-agent) |

## Build agent

In [Jenkins](https://www.jenkins.io/doc/book/managing/nodes/), an agent is a process that connects a [node](node.md#a-place-to-run-work "The node hosts work. The agent connects it to the controller.") to the controller. Several **executors** on that node can run jobs. [Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/agents?view=azure-devops) describes an agent as the computing infrastructure with the software installed, running one job at a time.

“We have six agents” doesn’t tell you how many console builds can run together. Count [eligible job slots](../game/build-farms.md "A slot without the required platform tools can’t take this job.") and check what they share. Compare [workers, runners and executors](worker.md#what-runs-the-work).

## Coding or investigation agent

An assistant might choose what to inspect next, call tools or propose an edit. [Anthropic’s terminology](https://www.anthropic.com/engineering/building-effective-agents) distinguishes a model directing its own steps from a workflow following a prescribed path. The label alone doesn’t tell you what the tool can read or change.

If the assistant stops responding after requesting a build, check the job history before requesting another one. The [investigator](../agent-triage.md "Ask which record supports the diagnosis.") and the [worker running the check](worker.md) can stop independently.

## Navigation agent

[Unity’s NavMesh Agent](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshAgent.html) helps a character move through a scene using a map of walkable surfaces. If a guard stops at a bridge while the rest of the game keeps moving, check where the guard was told to go and whether a route exists. A navigation agent needn’t use a trained model.

## Learning agent

In [Unity ML-Agents](https://docs.unity3d.com/Packages/com.unity.ml-agents@4.0/api/Unity.MLAgents.Agent.html), an agent collects observations and receives actions from a **policy**, the rule or model that chooses what to do. A guard could use a policy to choose a destination and a navigation component to get there. Did it choose the wrong destination, or fail to reach the right one?

## Telemetry agent

In [OpenTelemetry’s agent deployment pattern](https://opentelemetry.io/docs/collector/deploy/agent/), a collector runs alongside the application or on the same host. If the chart stops updating, check for [local evidence](signals.md#when-nothing-arrived "Missing observations can mean a reporting failure rather than a stopped game.") before restarting the game.

“Job 18 is still streaming frames. The guard stops at the first plank. The last movement event on the device is newer than the last one on the dashboard.” These observations give the gameplay and monitoring teams different things to investigate. Neither calls for another build yet.
