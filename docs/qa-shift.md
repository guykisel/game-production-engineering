---
tags: [Worked example, Economics, Collaboration]
---

# Delayed builds and QA schedules

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/qa-shift.md)</span>

A late build can block part of a test plan without leaving the whole group idle. Record which checks still need the missing candidate.

If you need a decision before people arrive, [work out when to reschedule the playtest](working/blocked.md#when-to-reschedule-a-playtest).

Suppose a studio books twelve testers from a QA vendor for an eight-hour shift. Under this agreement, the studio pays for the whole shift whether the build arrives or not.

At 9:00 the testers are ready. The package won’t launch. At 10:30 a replacement is installed and working.

**The build was an hour and a half late. The team lost eighteen person-hours of access to the candidate.** That’s almost a fifth of the 96 person-hours booked.

| What could the team do while waiting? | Time with no useful work |
| --- | ---: |
| Nothing else was ready | 18 person-hours |
| Six testers could verify unrelated fixes for half an hour each | 15 person-hours |
| Everyone had useful work on an earlier version for the full delay | 0 person-hours |

In all three cases, the new candidate missed the same test window. In all three, the invoice is the same. If the team needs another paid shift to finish, that’s an **additional expense**. If the release goes ahead with less coverage, ask which checks were dropped.

## When did someone know?

A launch check on the vendor’s setup before the shift might buy enough time to replace the package. If not, early notice might let the test lead rearrange the work. A previous build helps only if there’s still something worth testing on it.

Track when the partner could start the assigned test, not just when [CI](concepts/ci.md) finished uploading the files.

[Partner workspaces](game/partners.md) · [Playtest readiness](game/playtests.md) · [Cost transfer](concepts/unit-cost.md) · [The value of a deadline](playtest.md)

**Source trail:** [Evidence for engineering investments](sources/measurement.md)

<!-- AUTHOR NOTES: Synthetic paid reservation with a fixed eight-hour window. Contract terms, alternatives and opportunities to reschedule vary. No assumption that completed tests scale linearly with person-hours. -->
