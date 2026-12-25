---
tags: [Model, Capacity]
defines: [queuing, queueing, utilization, queue]
---

# The queueing rule of thumb

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/queueing.md)</span>

**As a busy resource runs out of spare capacity, a small increase in utilization can cause a large increase in waiting.** With variable demand, the last few percent of idle time may be what lets a worker catch up after a burst.

Here’s a way to remember the shape. In a simple single-worker model, **halving spare capacity doubles average turnaround**. Waiting alone grows even faster in relative terms.

| Utilization | Spare capacity | Mean wait | Mean turnaround |
| ---: | ---: | ---: | ---: |
| 50% | 50% | 1× | 2× |
| 75% | 25% | 3× | 4× |
| 80% | 20% | 4× | 5× |
| 90% | 10% | 9× | 10× |
| 95% | 5% | 19× | 20× |

The multiples are relative to **mean service time**. At 90% utilization a ten-minute job takes 100 minutes on average in this model: 90 waiting and ten running.

## Where the numbers come from

For a stable M/M/1 queue with Poisson arrivals, independent exponential service times, one worker and no abandonment, write utilization as *u* between zero and one, excluding one.

- Mean wait = mean service time × *u* / (1 − *u*).
- Mean turnaround = mean service time / (1 − *u*).

There’s no universal 80% cutoff. Regularly spaced jobs can wait zero at high utilization. A pool of interchangeable workers behaves differently from one worker. Check variability and which workers can actually take the job before applying the queuing rule of thumb.

At or above capacity, stop using the steady-state formula. [Track the backlog](lindley.md) through [the after-lunch rush](../capacity-ceiling.md).

## References

- [Larson and Odoni, Single-server queue](https://web.mit.edu/urban_or_book/www/book/chapter4/4.6.1.html)
- [Wikipedia, M/M/1 queue](https://en.wikipedia.org/wiki/M/M/1_queue)
- [Wikipedia, Kingman’s approximation for a more general single server](https://en.wikipedia.org/wiki/Kingman%27s_formula)

## Used in

[Game build farms](../game/build-farms.md) · [Queue delays below full utilization](../queue.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
