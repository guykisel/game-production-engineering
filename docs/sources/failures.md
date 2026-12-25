---
tags: [Reference, Builds, Operations, AI]
---

# Evidence for build failure diagnosis

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/failures.md)</span>

Two jobs can report the same error for different reasons. Similarity can help find a previous investigation. Assigning a cause to the current failure takes evidence from the current run.

## Papers for further research

| Research question | Paper | Material checked |
| --- | --- | --- |
| How can a build assistant introduce its diagnoses without taking action? | [A Multi-Tenant Agentic Assistant for Continuous-Integration Build-Failure Triage](https://doi.org/10.2139/ssrn.7805258) — Tiwari et al. (2026), SSRN preprint | Abstract |
| Did this change cause the failure? | [Is this build failure related to my patch? An empirical study of unrelated build failures in continuous integration](https://doi.org/10.1007/s10664-026-10874-8) — Huang et al. (2026), Empirical Software Engineering | Abstract |
| Have we seen a similar failure before? | [Near-Duplicate Build Failure Detection from Continuous Integration Logs](https://doi.org/10.1145/3727582.3728691) — Li et al. (2025), Proceedings of the 21st International Conference on Predictive Models and Data Analytics in Software Engineering | Abstract |
| Which failures belong in a study of code changes? | [Studying the Impact of Noises in Build Breakage Data](https://doi.org/10.1109/TSE.2019.2941880) — Ghaleb et al. (2019), IEEE Transactions on Software Engineering | Abstract |
| Can we predict a failure before the build finishes? | [Predicting continuous integration build failures using evolutionary search](https://doi.org/10.1016/j.infsof.2020.106392) — Saidani et al. (2020), Information and Software Technology | Bibliographic record only |

## Following the research into tools and other fields

The papers below are leads for further reading. “Abstract” means the abstract was checked, not the full study. “Record” means bibliographic details only. Repository links point to the inspected documentation at a specific revision. The code and datasets weren’t run.

### Brown builds and game engines

Huang and colleagues cite [Towards language-independent brown build detection](https://doi.org/10.1145/3510003.3510122) (Olewicki et al., 2022, abstract). The authors use **brown build** for a failure that can mislead someone assessing the source change. Their study with a game industry partner compared logs with earlier failures across six closed projects and Graphviz. A failure unrelated to the patch can still indicate a real problem with the build service.

- **Implementation:** [Ubisoft La Forge’s brown build detector](https://github.com/ubisoft/ubisoft-laforge-brownbuild/tree/323be2a1f101f80441dade06d9c77a3b6864aa01) describes extracting vocabulary from job logs and classifying jobs with XGBoost. The public Graphviz data isn’t a sample of the studio’s private builds.
- **Changing workloads:** [On the Costs and Benefits of Adopting Lifelong Learning for Software Analytics](https://doi.org/10.1145/3639477.3639717) (Olewicki et al., 2024, abstract) returns to brown builds and risk prediction. Search for *model drift* when an engine or logging change makes old classifications less useful.
- **Instrumentation overhead:** Following Olewicki’s other work leads to [Assessing the Feasibility of Selective Instrumentation for Runtime Code Coverage in Large C++ Game Engines](https://arxiv.org/abs/2601.16881) (Gauk et al., 2026, arXiv abstract). The authors report results on two production test suites. Check both frame time and whether the instrumented game still exercises the intended behavior. Code coverage and [telemetry cardinality](../game/telemetry-cardinality.md) measure different things.

### Reruns and lost evidence

[Empirical Study of Restarted and Flaky Builds on Travis CI](https://doi.org/10.1145/3379597.3387460) (Durieux et al., 2020, record) has a companion [Travis Listener](https://github.com/tdurieux/Travis-Listener/tree/0e3d2c45b55570688e9454ffa84314ab35a2a4be). Its README explains why the researchers collected live records: restarting a build could overwrite the original information. Check what survives a rerun before using a historical export to count failures.

The README links to [travis-collector](https://github.com/tdurieux/travis-collector/tree/246681c49439a6a399448015be2ef6ad203e49a8), which identifies [An Analysis of 35+ Million Jobs of Travis CI](https://doi.org/10.1109/ICSME.2019.00044) (Durieux et al., 2019, record). Keep jobs, builds and attempts separate when comparing studies.

| Follow-up question | Paper | Material checked |
| --- | --- | --- |
| How does build duration relate to failure? | [Studying the Interplay Between the Durations and Breakages of Continuous Integration Builds](https://doi.org/10.1109/TSE.2022.3222160) — Ghaleb et al. (2023) | Record |
| Which builds reach a time limit? | [Characterizing Timeout Builds in Continuous Integration](https://doi.org/10.1109/TSE.2024.3387840) — Weeraddana et al. (2024) | Record |
| What can reruns reveal about jobs marked successful? | [On the Illusion of Success: An Empirical Study of Job Reruns and Silent Failures in Industrial CI](https://arxiv.org/abs/2509.14347) — Aïdasso et al. (2026 revision) | arXiv abstract |
| Do reruns reflect flaky tests, network failures or dependency problems? | [Understanding and Detecting Flaky Builds in GitHub Actions](https://arxiv.org/abs/2602.02307) — Ge and Zhang (2026) | arXiv abstract |
| What work goes into maintaining CI caches? | [The Promise and Reality of Continuous Integration Caching: An Empirical Study of Travis CI Builds](https://arxiv.org/abs/2601.19146) — Ghaleb et al. (2026) | arXiv abstract |

### Agent evaluation and log parsing

A later paper citing Li and colleagues, [GHA-Agent: A Multi-Agent Framework for GitHub Actions Log Parsing](https://doi.org/10.1145/3849478) (Wu et al., 2026, abstract), distinguishes finding errors in a log from evaluating a diagnosis. The [GHA-Bench replication package](https://github.com/xiaoxiaodexiaoshutiao/GHA-Tools/blob/7371c7f0d6c8957c3d15bddddbcb01c3f4012e0d/GHA-Bench/README.md) describes 323 cases and line annotations. Its basic and complex groups reflect log length. A long log needn’t imply a difficult diagnosis. Keep original line numbers when comparing extracted evidence with the annotations.

## Which failure belongs to this change?

[Google’s troubleshooting chapter](https://sre.google/sre-book/effective-troubleshooting/) describes deriving predictions from competing explanations. For a build, ask what the producer and consumer would each report if the wrong object were requested.

The following findings come from the papers’ abstracts. They concern different populations and different definitions of a failure.

- [Huang and colleagues](https://doi.org/10.1007/s10664-026-10874-8) studied 77,354 failed builds across seven open source projects. A genuine failure may be unrelated to the change that triggered the run. Their prediction results varied across projects. A similarity score doesn’t identify a responsible developer.
- [Ghaleb and colleagues](https://doi.org/10.1109/TSE.2019.2941880) examined 350,246 builds across 153 projects using Travis CI. Connection errors and timeouts can distort a study of development changes. Keep those failures when studying the reliability of the service itself.
- [Li and colleagues](https://doi.org/10.1145/3727582.3728691) labeled near-duplicates using the same failing tests. A test that checks whether a level loads might fail because the package lacks the level or because the client can’t start. The label alone doesn’t distinguish those causes.

A citation search also connects the Huang and Li papers to [a study of build failure prediction](https://doi.org/10.1016/j.infsof.2020.106392). Only the bibliographic record was checked for that study. Predicting whether a build will fail, finding a similar failure and explaining this failure are three different tasks.

## Which operation produced the evidence?

[GitHub Actions variables](https://docs.github.com/en/actions/reference/workflows-and-actions/variables) distinguish a workflow run from an attempt. The [OpenTelemetry conventions for pipeline spans](https://opentelemetry.io/docs/specs/semconv/cicd/cicd-spans/) allow a task run ID to recur across pipeline runs. Preserve the enclosing run when joining records. Check which fields the installed tools actually emit.

[Bazel’s Build Event Protocol](https://bazel.build/remote/bep) connects events through announced children. Events can arrive from concurrent actions. A child can report an abort rather than its expected result. This gives a consumer more information about missing work than the order of messages in a combined log. Other tools may offer no such completeness check.

## What left the tool?

[Sentry’s grouping documentation](https://docs.sentry.io/concepts/data-management/event-grouping/) describes fingerprints. Its Python documentation distinguishes [custom context](https://docs.sentry.io/platforms/python/enriching-events/context/), [collected data](https://docs.sentry.io/platforms/python/data-management/data-collected/) and [filtering](https://docs.sentry.io/platforms/python/configuration/filtering/). The [SDK options](https://docs.sentry.io/platforms/python/configuration/options/) changed across major versions. Check the installed version before copying settings.

In a local check with [Sentry’s Python SDK 3.1.0](https://pypi.org/project/sentry-sdk/3.1.0/), three synthetic error events went through a `before_send` callback. It dropped one event and removed a test field from the other two. An in-memory transport received two distinct event IDs with the same supplied fingerprint.

The marker in the removed field was also a literal on the line that captured the event. It survived in the attached stack frame’s source line. Repeating the check with `data_collection={"frame_context_lines": 0}` removed that copy. This checks one marker in two client events. It doesn’t establish that other fields are safe or that a server received, stored or grouped anything.

A fingerprint has a tool-specific meaning. [GitHub code scanning](https://docs.github.com/en/code-security/reference/code-scanning/sarif-files/sarif-support) uses partial fingerprints to match findings across uploaded analysis results. A change in file paths can create duplicate alerts. Neither those fingerprints nor a Sentry issue ID identify the build attempt.

## How much authority should the investigator have?

[A preprint by Tiwari and colleagues](https://doi.org/10.2139/ssrn.7805258) describes a build assistant that first records suggestions privately, then shows suggestions to users. The abstract reports early deployment, not a controlled accuracy study. Actions requiring approval were future work. [OpenAI’s agent safety guidance](https://developers.openai.com/api/docs/guides/agent-builder-safety) discusses handling untrusted input across tool calls. A diagnostic record can contain text supplied by the very change under investigation.

## In the guide

- [Differential diagnosis of a failed build](../practice/build-failure.md)
- [Failure events across build tools](../game/failure-events.md)
- [Agent-assisted build failure analysis](../agent-triage.md)
- [All source trails](index.md)
