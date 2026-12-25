---
tags: [Explainer, Collaboration, Operations]
---

# What does a game production engineer do?

> [!WARNING]
> **Generated draft · needs rewrite**

“The build is green but it crashes on launch!”

What went green? Did the build job produce a package, or did it also install and launch that package on the kind of machine QA is using? Are we even looking at the same version?

Suppose twelve people are about to try a new level. QA confirms the package ID. The job compiled the game and packaged it successfully. It never started the game.

The engineer tries the package on a clean test machine and sees the same crash. The startup log names a missing library. It’s already installed on the programmers’ machines along with their development tools. The team left it out of the installer.

Now there are two decisions. Can the group use yesterday’s build? Only if it contains the level they came to try. And how will the team know the installer is fixed? Try the corrected package on a clean machine before sending it to the group.

## What happens tomorrow?

The engineer adds a check that installs the package on a fresh test machine and starts the game. The report now distinguishes “packaged” from “reached the main menu.” That won’t tell anyone whether the level is fun. It gives the people who can answer that question a better chance to spend the afternoon playing it.

**Game production engineers build, operate and improve the systems people use to make, test and deliver games.** If the team designs cars, think of the people who design, run and maintain the [factory and the robots on the assembly line](../factory.md). The idea is to leave artists more time to make art and designers more chances to try an idea.

Sometimes the job starts before anyone asks for help. [What are people quietly doing to keep the playtest on schedule?](friction.md)

## Which part of the job are you trying to explain?

- **Working together:** [Agree on the outcome and the limits of an investigation](mandate.md).
- **Hiring:** [Write the job description](hiring.md) around the work your team needs covered.
- **Planning:** [Make room for support and small fixes](operations.md) alongside project work.
- **Judgment:** [Raise the alarm and know when to act](authority.md), even when someone else makes the decision.
- **Technical depth:** [Use statistics and dependency graphs](math.md) to find what a summary hides.
- **Improvement:** [Keep the evidence when a retry works](retries.md) and get it to someone who can use it.

This is a fictional example. [Related job titles](../terms/roles.md) describe different parts of the work. [Public roles and practitioner writing](../sources/discipline.md) show several ways to divide it.
