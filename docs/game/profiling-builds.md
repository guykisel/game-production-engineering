---
tags: [Explainer, Builds, Measurement, Economics]
---

# Profiling C++ builds

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/profiling-builds.md)</span>

Separate [compiler](../terms/compilation.md) time from the time spent waiting for a worker. Then check whether [compilation](code-builds.md) delays the result the team needs.

The step log can show how long a job waited for a remote slot. The full timeline shows whether packaging waited for compilation or for a longer content [cook](content-builds.md "Time spent converting assets can hide any gain from compiling code faster.").

For a slow editor reload, time a one-line edit through to the moment you can try it. For a missed QA cutoff, pull up the last few late builds.

If you’ve already isolated compilation, [skip to the profiling tools](#profiling-the-compiler).

## What would finish sooner?

Open the [CI](../concepts/ci.md) run in your browser. [GitHub Actions](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs), for example, shows how long each step took. Log timestamps may be enough. Sketch when the request arrived, when work started, which steps overlapped and when QA could actually play. Include retries and gaps between jobs.

In [this example](../path.md), code takes eight minutes and the cook takes fifteen. They start together. Packaging waits for both. **Cutting compile time in half saves QA zero minutes** if the cook is unaffected. You might still free up a scarce worker for another job.

Check several comparable runs. Does code finish last on the days you miss the cutoff? By how much? If the logs stop at upload, [follow the package to the device](../trace.md). If you already have [OpenTelemetry traces](../concepts/traces.md), look for that handoff. If you don’t, a package ID and a launch timestamp might answer the question.

## What’s the likely payoff?

Suppose a small change could save 20 seconds on 300 daily editor iterations. That’s 100 minutes of shorter waits a day if it works every time. How often does the edit take that path? How often is someone waiting? Try it on a common edit before committing the week. If only a quarter of those iterations benefit, the estimate falls to 25 minutes a day even before accounting for overlap with other work.

Compare the likely benefit and upkeep with [the next best use of the time](../margin.md). A cheap fix to a frequent delay can beat an expensive fix to the longest step. That’s why it helps to [explain the original problem](../concepts/xy-problem.md) alongside the proposed fix.

[Compare the options and record a follow-up](../decision.md) if the investment is still in doubt.

## Profiling the compiler

If the timings point to code, separate compilation from linking and waiting for remote work. For compilation:

- **MSVC:** [Build Insights’ Included Files and Include Tree views](https://learn.microsoft.com/en-us/cpp/build-insights/tutorials/build-insights-included-files-view?view=msvc-170) show which headers cost time to parse and how they got included.
- **Clang:** [`-ftime-trace`](https://clang.llvm.org/docs/ClangCommandLineReference.html) writes a JSON timing trace. Start with a source file that actually recompiles on the edit you care about.

Microsoft’s [code generation case study](https://devblogs.microsoft.com/cppblog/improving-code-generation-time-with-cpp-build-insights/) uses the Chakra JavaScript engine. Its timing results apply to that example. For audio, the [CppCast episode 240 description](https://cppcast.com/cpp-build-insights/) lists build profiling with `vcperf` as a discussion topic.

Time the same workflow again after the change. [Adding up compiler time across cores](fan-out.md) won’t tell you how much sooner someone could try the game.

<!-- AUTHOR NOTES: Hypothetical workload. The 100 minutes are aggregate elapsed waits, not a claim about productive hours or payroll. -->
