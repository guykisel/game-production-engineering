---
tags: [Worked example, Builds, Capacity]
---

# Scheduling work on a shared build farm

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/farm-scheduling.md)</span>

When a [worker](build-farms.md) becomes free, check which jobs it can run, which deadlines are at risk and how long other jobs have already waited. A priority change can shorten one queue by lengthening another.

## Leave a worker idle or start another job?

Suppose a multiplayer test needs both lab machines at once for 15 minutes and must finish by 10:30. At 10:00 one machine is free. The other is busy until 10:10. A 20-minute background job and a six-minute preflight each need one machine. Assume jobs can’t be interrupted and setup time is included.

| Start on the free machine | Earliest multiplayer test | Result |
| --- | --- | --- |
| Nothing | 10:10–10:25 | Ten idle minutes. |
| Background job | 10:20–10:35 | Misses the deadline by five minutes. |
| Preflight, then reserve the machine | 10:10–10:25 | Four idle minutes and a preflight result. |

Running a shorter job in the gap without delaying the reservation is called **backfilling**. A six-minute average isn’t a guarantee. If a cold start could take 20 minutes, use a safer estimate, another machine or a job that can stop without losing important work.

## Keep other work moving

- Limit how many workers one batch can occupy. Apply the limit to the work, including automated retries and agent-generated jobs, rather than assuming every request is independent.
- Track the oldest eligible job in each queue. If quick checks repeatedly displace a long verification run, reserve a start time for it. Show who can override the reservation and what slips.
- Separate waiting for capacity from waiting for an eligible worker. Raising priority won’t install a missing SDK or make a console available.
- Before adding workers, replay a busy period with the proposed rule. Compare deadlines missed, queue ages, completed work and time lost restarting interrupted jobs. Include days when a worker was unavailable.

[Slurm’s scheduling guide](https://slurm.schedmd.com/sched_config.html) explains how backfilling depends on time estimates. [Kueue’s queueing policies](https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/) illustrate the difference between blocking behind an older job and admitting a later job that fits available quota. Admitting work that fits doesn’t itself protect a future reservation.

[SEGA and Epic on sharing build resources](../sources/unreal-fest.md#where-does-the-build-time-go) · [Planning release capacity](release-capacity.md) · [Queues and utilization](../concepts/queueing.md)
