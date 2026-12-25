---
tags: [Worked example, Operations, Economics]
---

# Recurring recovery work and prevention

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/toil.md)</span>

Repeated recovery costs time and interrupts other work. Both the number of interruptions and their duration matter.

Ten manual recoveries at six minutes each take the same hour as three at twenty minutes each. The first pattern interrupts someone seven more times.

A faster reset can still be worth building. It can also leave the same person doing resets every afternoon. Keep a count of repeats by cause alongside the time to recover.

If one bad input accounts for most resets, compare a better reset button with rejecting that input before it reaches the worker. Count the work the rejection creates for the person submitting it.

[Capability traps and the Ops death spiral](concepts/capability-trap.md) · [Work pressure](practice/pressure.md) · [Handing off before vacation](practice/cover.md)

## When to automate

A useful rule of thumb: do the work by hand once or twice to learn the steps, then automate the parts you keep repeating. Count repeats across the team. If six people each copy the same fields once, the team has already done it six times.

Sometimes the first manual pass costs more than automating it. For a [stale content report](game/stale-content.md#automate-the-handoff), adding a link to the package inventory when the build finishes may take less time than finding it later. Start there even if the diagnosis still needs a person.

[Removing a manual copy step](principles/work.md) · [General principles](principles/index.md)

## Background

[Operating a game pipeline](game/operations.md) · [Operational toil](concepts/toil.md)

## Related questions

- [When is an internal failure an incident?](incidents.md)
- [What would make another week of engineering worthwhile?](value.md)
- [When should teams share the machinery?](sharing.md)

<!-- AUTHOR NOTES · Mechanism · proposed, not copy
Is the next hour better spent on restoration, diagnosis or removing recurrence?

- Separate novel incidents from recurring manual recovery. Model a possible loop: recurring interruptions displace prevention, leaving the same failure to recur.
- Compare the cost of the whole failure class with the next intervention, not mean time per ticket alone.
- Synthetic: Ten recoveries at six minutes each cost as much responder time as three at twenty. A shorter incident can coexist with more people blocked.
- Push back: Urgent recovery can be the right choice. Recurrence may reflect workload growth; normalize by exposure and inspect total cost too.
- Check: Would the proposed change actually have prevented the last few events? Who checks back after rollout when attention moves elsewhere?
- Figure idea: Use the two equal-hour examples; a loop diagram only if the reinforcing mechanism needs explanation.

Source leads (verify before citing):
- Google SRE · Eliminating Toil (2016): Recurring operational work vs durable engineering. Local staffing goals are not prescriptions.
  https://sre.google/sre-book/eliminating-toil/
- Keating et al. · Overcoming the Improvement Paradox (1999, abstract): System feedback can erase apparent improvement. Non-game settings.
  https://web.mit.edu/jsterman/www/EMJPaper.html
- Google SRE · Postmortem Culture (2016): Action items and discoverability across teams.
  https://sre.google/sre-book/postmortem-culture/
-->
