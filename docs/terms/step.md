---
tags: [Reference, Builds, Verification]
defines: [step]
---

# Step

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/step.md)</span>

“Step 3 failed” is useful only with the sequence it belongs to. In a bug report, step 3 might be “load the old save.” In the automation log it might be “copy saves to device.” If copying failed, the game may never have tried to load anything.

## Step, job and stage

A **step** here is one named action in a procedure. In [GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), a [job](job.md) can run several steps. In [Jenkins Pipeline](https://www.jenkins.io/doc/book/pipeline/), a stage can group steps under a name such as Test. A team might use “test stage” for an entire set of jobs.

For a failed upgrade check, record the last completed action on each side: “The installer copied the save. The player selected Continue. No checkpoint appeared.” Compare [what the tool reported](result.md) with [what the test required](tests.md).

A **simulation step** is different again. It advances the game world. It needn’t coincide with a [displayed frame](game-loop.md).
