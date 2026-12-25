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

## How concerns reach leadership

**Employee voice** includes speaking up with concerns or suggestions. **Issue selling** concerns how an issue gets management attention. Neither tells you whether the proposed change is sound. In the [playtest planning example](../practice/raise.md), a manager can take the problem seriously and decide against the proposed schedule.

- **What gets a problem onto the agenda?** Dutton and Ashford’s [Selling Issues to Top Management](https://doi.org/10.2307/258903) (1993, abstract) develops a framework for studying limited management attention. Dutton et al.’s [Moves That Matter](https://doi.org/10.2307/3069412) (2001, abstract) examines 82 accounts, including how managers presented an issue, whom they involved and when they raised it. Accounts of strategy aren’t a controlled test of what persuades someone.
- **What does the recipient contribute?** Detert and Burris, [Is the Door Really Open?](https://doi.org/10.5465/amj.2007.26279183) (2007, abstract), studied 3,149 employees and 223 managers in a restaurant chain. Perceived openness was associated with speaking up. [Burris’s follow-up work](https://doi.org/10.5465/amj.2010.0562) (abstract, one field study and two experiments) found less favorable responses to challenging than supportive input. Ask whether the same evidence would get a different hearing if it supported the current plan. Don’t make the reporter responsible for the recipient’s reaction.
- **What transfers to software teams?** Alami, Zahedi and Krancher, [Antecedents of psychological safety in agile software development teams](https://doi.org/10.1016/j.infsof.2023.107267) (abstract, 18 interviews and a survey of 365). Psychological safety concerns the perceived interpersonal risk of speaking up. The authors highlight collective decisions and leadership responsibility. They didn’t find that autonomy or spare time promoted safety in this study. A team can have time to investigate and still hesitate to challenge a commitment.
- **What might the evidence miss?** [Morrison’s review of employee voice and silence](https://doi.org/10.1146/annurev-orgpsych-120920-054654) (2023, abstract) identifies limits in how the field studies voice. [Monte et al.](https://doi.org/10.5753/sbes.2025.9974) (2025, abstract) examined 54 Stack Exchange discussions about agile teams. Useful for finding situations to ask about, not estimating how many people stayed silent.

For a practitioner introduction, [Get the Boss to Buy In](https://hbr.org/2015/01/get-the-boss-to-buy-in) brings together Ashford and Detert (listing and summary preview only). The shared authors make it a route into the research, not an independent replication.

## Asking for help and learning from incidents

[DevOps Paradox 274](https://www.devopsparadox.com/episodes/what-is-the-xy-problem-274/) · [YouTube](https://www.youtube.com/watch?v=ZYoPdCxLqtk). The episode description identifies the XY problem as the topic. The recording was not used as evidence.

[The XY problem](https://xyproblem.info/) asks for the broader goal alongside the attempted fix. [Don’t Ask to Ask](https://dontasktoask.com/) addresses avoidable conversational delay. Neither gives a reason to withhold a direct answer from someone who’s already narrowed the problem down.

The [Institute for Healthcare Improvement](https://www.ihi.org/library/tools/5-whys-finding-root-cause) describes repeated questioning and explicitly allows multiple causes. [AHRQ’s summary of a critique](https://psnet.ahrq.gov/issue/problem-5-whys) warns against oversimplifying complex failures. Compare a [game incident with two branches](../practice/after.md): what put the wrong pack on the device, and why didn’t the readiness check notice?

[Google’s incident management chapter](https://sre.google/sre-book/managing-incidents/) separates coordination, operations and communication. A small team may combine roles. Check that someone is still updating the people waiting and that a handoff has actually been accepted.

[HSE’s work design framework](https://www.hse.gov.uk/stress/standards/overview.htm) and [WHO’s mental health at work guidance](https://www.who.int/news-room/fact-sheets/detail/mental-health-at-work) support looking beyond individual coping to [working conditions](../practice/pressure.md). Neither establishes the cause of a particular person’s stress.

**Open question:** If the next responder can follow the instructions but lacks authority to act, which part of the handoff should change?
