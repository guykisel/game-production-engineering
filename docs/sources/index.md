# Research library

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/index.md)</span>

Find studio presentations, engineering articles, research papers and technical documentation by subject. The notes distinguish reported results from recommendations and flag sources that still need review.

[Compare game studios](studios.md) · [Explore live game production](live-games.md) · [Find staffing and investment data](investment.md) · [Assess the evidence](#how-to-read-the-evidence)

[Building and shipping](#building-and-shipping) · [Testing games](#testing-games) · [Running the service](#running-the-service) · [Roles and responsibilities](#the-discipline-and-the-job)

## Conference talks and recordings

- [Unreal Fest: Epic, SEGA, Riot, Rare, Embark and smaller teams](unreal-fest.md)
- [GDC, PIPELINE and AWS re:Invent: release planning, tools, testing and deployment](live-games.md#gdc-and-other-conference-recordings)

## Introductions to share

Choose one example that starts with a decision the reader recognizes. These are teaching materials, not studies of how well people learn from them.

| Starting point | What to share | What to look for |
| --- | --- | --- |
| Someone who plays games but doesn’t work on build systems | Factorio’s [Marathon testing](https://factorio.com/blog/post/fff-186) | A single short development update puts playtesting a new recipe balance beside automated checks. Which changes did the team need to play to judge? |
| A lead considering AI coding tools | [Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html) | Use the opening diagrams to compare “Did we build it?” with “Did it help?” Try [planning a playtest](../ai-workflow.md). |
| A manager wondering where the week went | [The Phoenix Project](https://itrevolution.com/product/the-phoenix-project/) | A fictional IT manager has to deliver a project while other demands compete for the same people. Publisher description checked. For a shorter account, try [Cutler on operational overload](tools.md#operations-overload-and-capability-traps). |
| A group ready to investigate one delay | [DORA’s value stream mapping guide](https://dora.dev/guides/value-stream-management/) | Use the group exercise to follow a single change. For games, extend the map to the first useful observation on a device. |
| Someone who prefers to draw or experiment | [LOOPY](https://ncase.me/loopy/) and [Causal Loop Construction: The Basics](https://thesystemsthinker.com/causal-loop-construction-the-basics/) | Sketch what happens when urgent fixes take time away from prevention. The tool’s introduction describes drawing and changing simulations. Arrows express assumptions, not measured effects. |
| A facilitator looking for a group activity | [MIT Sloan’s Beer Game](https://mitsloan.mit.edu/teaching-resources-library/mit-sloan-beer-game-online) | The teaching description introduces delays and coordination through a multiplayer supply chain simulation. Check access terms. Unlike orders for inventory, a superseded build request may be worth cancelling. |

## The discipline and the job

- [Issue selling, employee voice and management response](people.md#how-concerns-reach-leadership)
- [Ironies of automation and human oversight](agents.md#when-people-have-to-take-over)
- [Build, CI, DevOps, tools and release jobs across companies](jobs.md)
- [Live game production: overlapping releases, test coverage and service incidents](live-games.md)
- [Game studio comparisons: team size, game design, shared tools and live updates](studios.md)
- [How much to invest in tools, build engineering and developer infrastructure](investment.md)
- [Read public job descriptions alongside operational guidance](discipline.md)
- [Teaching managers about operational work: cases, simulations and training research](discipline.md#teaching-managers-about-operational-work)
- [Essays on engineering judgment](judgment.md)

## How production teams sustain a service

Start with the question that’s hard to answer at the planning meeting:

- **Who actually keeps this working?** [Richard Cook on adaptation](judgment.md) and [research on invisible work](tools.md#invisible-work). Look for routine corrections missing from the job history.
- **Why did five teams solve the same problem separately?** [Tucker and Edmondson on learning from failures](tools.md#when-recovery-hides-the-problem) and [Team Topologies](tools.md#team-topologies-and-platforms). Trace where knowledge stops moving between teams.
- **Why is the preventive fix always next?** [Cutler on the Ops death spiral and Repenning and Sterman on capability traps](tools.md#operations-overload-and-capability-traps). Compare what displaced the fix with what the next emergency required.
- **Which change would break the cycle?** [Meadows on leverage points and Google SRE on risk](tools.md#when-recovery-hides-the-problem). Check who receives evidence of a problem and who can act on it.

## Building and shipping

- [Incremental build decisions and dependencies](builds.md)
- [Interpreting cache hit rates](cache.md)
- [Validation of build worker images](workers.md)
- [Lock files and reproducible builds](dependencies.md)
- [Rebuilding and updating earlier releases](release.md)

## Testing games

- [From a CI job to a missing game asset](lint.md)
- [Observations available to automated tests](tests.md)
- [Test reports, retries and duplicate results](test-reports.md)
- [Test accounts and first-time player state](accounts.md)
- [A match, an allocation and a connection](matchmaking.md)
- [Paying for the right kind of test](multiplayer.md)
- [Visual differences between frames](visual.md)

## Running the service

- [Build farm capacity and waiting time](capacity.md)
- [Evidence for engineering investments](measurement.md)
- [Evidence for build failure diagnosis](failures.md) · [Papers for further research](failures.md#papers-for-further-research) · [Game studio research and replication tools](failures.md#following-the-research-into-tools-and-other-fields)
- [Evidence for AI-assisted software development](agents.md) · [Learning, collaboration and task volume](agents.md#effects-beyond-code-generation)
- [Testing and adoption of development tools](tools.md) · [Ops death spiral](tools.md#operations-overload-and-capability-traps) · [Team Topologies](tools.md#team-topologies-and-platforms) · [Diagnostic usability](tools.md#diagnostic-usability) · [Invisible work](tools.md#invisible-work) · [Software evolution](tools.md#maintenance-and-software-evolution)
- [Problem framing, human judgment and incident response](people.md)
- [Evidence behind the maturity matrix](maturity.md)

## About the guide

- [Checking AI-generated reference material](writing.md)

## How to read the evidence

- **Code links** point to specific revisions where practical. Read them as examples, not installation recommendations or claims about a project’s current deployment.
- **Conference references** with page numbers refer to the linked slide PDF, counting the cover as page one. An **abstract** is a lead, not a review of the recording. Some decks are large.
- **Reports and discussions** can reveal a failure mode or counterexample. They don’t establish how often it happens. Several posts from one project are one project’s history.

[Reference catalog](../concepts/index.md) · [Worked examples](../cases.md) · [Home](../index.md)

<!-- AUTHOR NOTES: Recheck historical examples before presenting them as current practice. -->
