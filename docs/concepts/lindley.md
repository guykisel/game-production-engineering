---
tags: [Model, Capacity]
defines: [queue overload, Lindley’s equation]
---

# Queue overload and Lindley’s equation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/lindley.md)</span>

Unfinished work carries over. Unused capacity doesn’t. A machine idle at noon can’t spend that spare hour at 2 p.m.

In a simple batch model, jobs arrive together at the start of each turn. Count the jobs waiting after the available workers take theirs:

`Next queue = max(0, previous queue + arrivals − available slots)`

The zero matters. If four slots go unused, you start the next turn with an empty queue, not a credit of four.

This is a form of **Lindley’s recursion**. The classic single-server version tracks the next customer’s wait: add the current customer’s service time to their wait, subtract the time until the next arrival, and stop at zero. The batch example counts equal jobs instead of minutes.

When arrivals consistently exceed capacity, the backlog grows unless work is dropped or diverted. To estimate recovery time, divide the backlog by the **spare** processing rate, assuming it stays positive and constant. Twelve waiting jobs at six spare starts per hour take two hours to clear.

[Lindley’s original paper](https://doi.org/10.1017/S0305004100027638) · [Queue-length formulation](https://en.wikipedia.org/wiki/Lindley_equation) · [AWS on queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/) · [The after-lunch build rush](../capacity-ceiling.md)

**Source trail:** [Build farm capacity and waiting time](../sources/capacity.md)

<!-- AUTHOR NOTES: Not a general formula for heterogeneous parallel workers. Track work remaining rather than counts for unequal job sizes. -->
