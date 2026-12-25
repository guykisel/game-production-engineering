---
tags: [Worked example, Measurement, Verification]
---

# Build failure rates and defect detection

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/failure-rate.md)</span>

More failed builds can indicate more defects, better detection or less reliable infrastructure. The job result alone doesn’t distinguish them.

Take the same 1,000 proposed changes through three hypothetical workflows. Each starts with 100 faulty changes. Every change reaches [CI](concepts/ci.md) once, after any local correction. Assume checks never flag good changes.

| Outcome | Original | Stronger CI | Stronger CI plus local checks |
| --- | ---: | ---: | ---: |
| Fixed before CI | 0 | 0 | 80 |
| Rejected by CI | 20 | 90 | 10 |
| Defects past both checks | 80 | 10 | 10 |
| CI rejection rate | 2% | 9% | 1% |

The stronger CI check looks worse by pass rate. It lets 70 fewer defects through. Moving 80 of those catches earlier makes CI look better again, with no further reduction in escapes.

Did the local check pay off? Find out how much earlier people could act and what every clean edit now costs. On a real project, you’ll also have to estimate the defects you missed.

[Rejections and escapes](terms/failure.md) · [Validation of automated checks](validation.md) · [Suite reliability](suite.md)

<!-- AUTHOR NOTES: Hold defect mix and scope fixed, one run per original candidate and no false positives. Use the same definition of escape in every column. -->
