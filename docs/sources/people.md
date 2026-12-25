---
tags: [Reference, Collaboration, Systems]
---

# Problem framing, human judgment and incident response

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/people.md)</span>

The evidence ranges from experiments on problem solving to informal advice about communication. These sources support different kinds of claims.

## A familiar answer can be hard to leave

- In [Sheridan and Reingold’s chess study](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0075796), researchers tracked attention to familiar moves. The effect differed when the familiar move was an outright blunder rather than a plausible but inferior choice. This isn’t a measurement of how often engineers overlook alternatives.
- In [Kahneman’s Nobel lecture](https://www.nobelprize.org/uploads/2018/06/kahnemann-lecture.pdf), look for “Attribute Substitution.” A judgment about an accessible property can stand in for a harder judgment. A team deliberately tracking an imperfect indicator hasn’t necessarily made that unconscious substitution.
- The [terminology history for Type III error](https://en.wikipedia.org/wiki/Type_III_error) distinguishes solving the wrong problem from other statistical meanings. [Kimball’s 1957 paper](https://doi.org/10.1080/01621459.1957.10501374) is a bibliographic lead; the full text wasn’t inspected here.

## Advice and metaphors

- [The history of the hammer analogy](https://quoteinvestigator.com/2014/05/08/hammer-nail/) includes Kaplan as well as Maslow. [GOV.UK’s guidance on user needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs) gives a practical alternative to starting with a solution.
- [Knuth’s discussion of optimization](https://pic.plover.com/knuth-GOTO.pdf), printed page 268, also makes a case for optimizing important code. It doesn’t prohibit thinking about performance early.
- [Chesterton’s fence](https://www.chesterton.org/taking-a-fence-down/), [the FreeBSD bikeshed discussion](https://bikeshed.com/) and [Seth Godin’s yak-shaving example](https://seths.blog/2005/03/dont_shave_that/) are memorable arguments, not empirical laws. [The game examples](../concepts/traps.md) are hypothetical.

## Asking for help and learning from incidents

[DevOps Paradox 274](https://www.devopsparadox.com/episodes/what-is-the-xy-problem-274/) · [YouTube](https://www.youtube.com/watch?v=ZYoPdCxLqtk). The episode description identifies the XY problem as the topic. The recording was not used as evidence.

[The XY problem](https://xyproblem.info/) asks for the broader goal alongside the attempted fix. [Don’t Ask to Ask](https://dontasktoask.com/) addresses avoidable conversational delay. Neither gives a reason to withhold a direct answer from someone who’s already narrowed the problem down.

The [Institute for Healthcare Improvement](https://www.ihi.org/library/tools/5-whys-finding-root-cause) describes repeated questioning and explicitly allows multiple causes. [AHRQ’s summary of a critique](https://psnet.ahrq.gov/issue/problem-5-whys) warns against oversimplifying complex failures. Compare a [game incident with two branches](../practice/after.md): what put the wrong pack on the device, and why didn’t the readiness check notice?

[Google’s incident management chapter](https://sre.google/sre-book/managing-incidents/) separates coordination, operations and communication. A small team may combine roles. Check that someone is still updating the people waiting and that a handoff has actually been accepted.

[HSE’s work design framework](https://www.hse.gov.uk/stress/standards/overview.htm) and [WHO’s mental health at work guidance](https://www.who.int/news-room/fact-sheets/detail/mental-health-at-work) support looking beyond individual coping to [working conditions](../practice/pressure.md). Neither establishes the cause of a particular person’s stress.

**Open question:** If the next responder can follow the instructions but lacks authority to act, which part of the handoff should change?
