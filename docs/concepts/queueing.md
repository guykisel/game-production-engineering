---
tags: [Model, Capacity]
---

# Queueing and utilization

> [!WARNING]
> **Generated draft · needs rewrite**

A useful rule of thumb: with variable arrivals and service times, waiting can grow sharply as utilization approaches 100%. There’s no universal safe percentage. For one stable M/M/1 queue with Poisson arrivals, independent exponential service times and no abandonment, mean time including service is **mean service time ÷ (1 − utilization)**. At 80% that’s 5 times service time; at 90%, 10 times.

## References

- [Larson and Odoni, Single-server queue](https://web.mit.edu/urban_or_book/www/book/chapter4/4.6.1.html)
- [Wikipedia, M/M/1 queue](https://en.wikipedia.org/wiki/M/M/1_queue)
- [Wikipedia, Kingman’s approximation for a more general single server](https://en.wikipedia.org/wiki/Kingman%27s_formula)

## Used in

[Game build farms](../game/build-farms.md) · [Why can a build queue grow before the farm is full?](../queue.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
