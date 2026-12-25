---
tags: [Reference, Collaboration, Systems]
defines: [XY problem]
---

# The XY problem

> [!WARNING]
> **Generated draft · needs rewrite**

The [XY problem](https://xyproblem.info/) is asking for help with an attempted solution (Y) without explaining the problem it’s meant to solve (X). It’s easy to do from either side of the conversation. The person answering can get just as invested in figuring out Y.

“How do I clear the shared cache?”

Maybe somebody needs to remove a known bad entry. Or maybe the editor shows a blue sign while the console still shows yesterday’s red one. The console could be loading an old content pack. Two jobs could have written to the same staging directory. Emptying the cache won’t fix either problem.

A useful reply: **“What did you expect to see, what happened instead, and what pointed you at the cache?”**

If they’ve already isolated a bad entry, help with that. If they haven’t, [compare the package with what actually ran](../game/stale-content.md) before throwing away evidence.

When asking for help, try including one alternative you’ve ruled out and how you checked. “The device loaded the right package, but the staged file was already red” gives the next person somewhere to start.

[Other ways to solve the wrong problem](traps.md) · [How to ask for help](../practice/talk.md)

[Is C++ compilation the right thing to optimize?](../game/profiling-builds.md) · [Would another worker save the playtest?](../workers.md)
