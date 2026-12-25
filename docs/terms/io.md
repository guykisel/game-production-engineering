---
tags: [Reference, Capacity, Measurement]
defines: [I/O, IOPS, bandwidth, byte, bit, transfer rate]
---

# I/O, bandwidth and transfer time

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/io.md)</span>

**Input/output (I/O)** moves data into or out of a program or device. Reading source files, writing compiled outputs and downloading a build all involve I/O. **Bandwidth** describes how much data a connection can carry per unit of time. Actual **throughput** is the rate you observe. [Latency](../game/network-tests.md) is how long an operation takes to get a response, or how long a transfer takes in one direction. Specify the endpoints.

## Bits, bytes and time

A **bit** is a zero or one. A **byte** is eight bits. In decimal units, a 1 Gb/s connection carries at most 125 MB/s before overhead. A 25 GB download would take at least 200 seconds at that rate if the link were the only constraint.

Binary units use different multipliers: 1 KiB is 1,024 bytes, 1 MiB is 1,024 KiB and 1 GiB is 1,024 MiB. Keep the units consistent when comparing a network rating with a file size.

## Operation count and size

**IOPS** counts input/output operations per second. At 1,000 reads per second, 4 KiB reads transfer about 3.9 MiB/s. At the same count, 64 KiB reads transfer 62.5 MiB/s. A device may hit its throughput limit before reaching that rate. A file isn’t an operation: the system can split, combine or cache reads.

Suppose a [P4 sync](p4-sync.md) needs 10,000 metadata requests, each taking 2 ms. Waiting for each reply before sending the next would spend 20 seconds on those requests. That’s a hypothetical serial path, not a prediction of one request per file. Batching, overlap and local checks change the result.

Compare time spent waiting for responses, transferring bytes and writing local files. A [P4 Proxy](../game/perforce.md) can reduce repeated transfers without speeding up local writes.

[Slow cache hits](../slow-hit.md) · [Download and install sizes](downloads.md)

## References

- [NIST: Binary prefixes](https://physics.nist.gov/cuu/Units/binary.html)
- [Amazon EBS: I/O size, operations and throughput limits](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-io-characteristics.html)
