---
tags: [Reference, Systems, Collaboration]
---

# Essays on complexity and engineering judgment

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/judgment.md)</span>

These essays offer different views on software complexity, failure and the work of coordinating teams. Their examples do not establish how often a problem occurs in game development.

## Should we replace the build system?

- [The Grug Brained Developer](https://grugbrain.dev/) uses satire to argue for keeping complexity in check. [Rich Hickey’s Simple Made Easy](https://www.infoq.com/presentations/Simple-Made-Easy/) asks whether the familiar choice actually separates concerns. A familiar pipeline script can still entangle packaging, approval and distribution.
- [Dan McKinley, Choose Boring Technology](https://mcfunley.com/choose-boring-technology) treats novelty as a limited budget. The number of tokens is a metaphor. A familiar tool nearing end of support might be the riskier choice.
- [Alexis King, Parse, don’t validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) argues for carrying forward what you’ve established about input. A parsed package manifest can rule out missing fields. It can’t guarantee the referenced files still exist.
- [Richard Gabriel, The Rise of Worse Is Better](https://www.dreamsongs.com/RiseOfWorseIsBetter.html) contrasts design priorities and adoption. Ask which compromises help a tool spread and which leave a studio with years of compatibility work. Compare [Brooks on essential complexity](../concepts/no-silver-bullet.md).

## Why did it work until yesterday?

[Richard Cook, How Complex Systems Fail](https://how.complexsystems.fail/) describes latent failures and people adapting to degraded conditions. Ask who has been quietly repairing the nightly build. [Perrow’s Normal Accidents](https://press.princeton.edu/books/paperback/9780691004129/normal-accidents) takes a stronger position on technological risk. This link is a publisher’s synopsis, not a review of the book. Neither establishes that a particular pipeline failure was inevitable.

[Joel Spolsky on leaky abstractions](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/) and the [distributed computing fallacies](https://en.wikipedia.org/wiki/Fallacies_of_distributed_computing) (secondary overview) suggest questions for a remote cache: what happens when latency rises or the network disappears? [Peter Welch’s Programming Sucks](https://www.stilldrinking.org/programming-sucks) is deliberately exaggerated humor, not an estimate of failure frequency.

## Who gets credit for getting the build out?

[Tanya Reilly’s Being Glue](https://www.noidea.dog/glue) asks how coordination work gets recognized. [Patrick McKenzie’s career essay](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/) argues for explaining business outcomes. If a maintainer spent the afternoon getting three teams to agree on a rollback, how would that show up in a review?

[Charity Majors on moving between engineering and management](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/) suggests a different career question: which skills would you like to keep practicing? Compare [Conway’s law](../concepts/conways-law.md) and [Brooks’s law](../concepts/brooks-law.md) before assuming another hire fixes a coordination problem.

## Coordination between specialists

[Malone and Crowston’s interdisciplinary review](https://doi.org/10.1145/174666.174668) treats coordination as managing dependencies between activities. A shared test kit, an export required by the game and a simultaneous multiplayer session call for different arrangements. [Follow one change from animation to combat](../coordination.md).

[Cataldo, Herbsleb and Carley](https://doi.org/10.1145/1414004.1414008) report shorter change request resolution times when actual coordination matched work dependencies. [Kwan, Schröter and Damian](https://doi.org/10.1109/TSE.2011.29) found a more complicated relationship with build success across build types in one distributed software project. These are different outcomes. Neither justifies scoring a team by how often two people communicate.

The three papers above were checked at abstract level. For the work of arranging and adjusting joint activity, follow [Schmidt and Bannon on articulation work](https://doi.org/10.1007/BF00752449) (bibliographic lead only).

[Public role descriptions and operational guidance](discipline.md)
