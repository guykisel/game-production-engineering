---
tags: [Reference, Verification, Operations]
---

# Test reports, retries and duplicate results

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/test-reports.md)</span>

A worker can finish a test, a collector can receive a report and a release check can accept the result. Each step needs different evidence. The [handheld save example](../game/test-reports.md) separates them.

## Change only the delivery order

Use four messages about a single save upgrade. Assume one [package](../terms/package.md#on-a-player-device) per target per candidate, and one worker execution per attempt. The plan requires the desktop result for candidate 42 and the outcome of a requested handheld retry for that candidate.

- A: desktop 42, attempt 1, pass.
- B: handheld 42, attempt 1, fail.
- C and D: two deliveries of the same handheld **41** result, attempt 2, pass.

A collector replaces the displayed result for a target whenever a message arrives. Try all 24 orders of the four labelled deliveries. The desktop always shows a pass. The handheld shows a pass unless B comes after both C and D. B is last among those three in eight orders, so **16 of 24 orders show two passes**. In every order the required retry is missing.

Now change C and D to candidate **42**. The same collector still shows two passes in 16 orders. This time the retry succeeded. Matching by candidate, target, case and attempt distinguishes the two histories in every order. Keep the first failure visible and apply the team’s retry policy separately.

These are enumerated examples, not estimates of how often a release decision is wrong. C and D have distinct delivery labels, not distinct test attempts. A real run may also need a package identifier, configuration, fixture version and worker execution ID.

## When success includes a skip

[GitHub Actions job conditions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions) describe a skipped job reporting success. That status doesn’t tell you that a game test ran. Inside a test report, [NUnit](https://docs.nunit.org/articles/nunit/technical-notes/usage/Test-Result-XML-Format.html) distinguishes passed, failed, inconclusive and skipped cases. Check the level at which the word appears.

Try this invented example with Python’s [unittest](https://docs.python.org/3.12/library/unittest.html#skipping-tests-and-expected-failures). Save it as `test_saves.py` and run `python -m unittest -v test_saves`. The strings stand in for save contents. No game or device is involved.

```python
import unittest


class Saves(unittest.TestCase):
    @unittest.skip("No handheld")
    def test_handheld(self):
        self.fail()

    @unittest.expectedFailure
    def test_desktop(self):
        self.assertEqual(None, "key")
```

Python 3.12.9 reported success with one skip and one expected failure. Neither case demonstrated a restored key. Change `None` to `"key"` and run it again. Now the assertion passes but the suite reports an **unexpected success** and fails. Review the expectation before blaming the save reader.

Compare [pytest’s `xfail` documentation](https://docs.pytest.org/en/stable/how-to/skipping.html). An unexpected pass (`XPASS`) doesn’t fail the suite by default. Strict mode changes that. Don’t transfer the exit status rule from one framework to another.

## Executed code and checked behavior

[Coverage.py’s branch example](https://coverage.readthedocs.io/en/latest/branch.html) shows how every statement can run while an alternate path remains untried. [Google’s testing blog](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html) discusses examining uncovered code and deliberately changing behavior to see if tests detect it. For a game example, compare [coverage of upgrade paths](../concepts/coverage.md) with [checking which player kept an item](../game/verification-maintenance.md).

## Check the boundaries in the tools you use

- **Unity to NUnit XML.** [Unity Test Framework 1.4.6](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html) documents `-testResults` and the NUnit format. [NUnit’s test case fields](https://docs.nunit.org/articles/nunit/technical-notes/usage/Test-Result-XML-Format.html) distinguish a display name, full name, result and optional label. A skipped or inconclusive case isn’t a pass. Record the installed game and device alongside the report if the report can’t establish them.
- **JUnit XML to GitLab.** [GitLab unit test reports](https://docs.gitlab.com/ci/testing/unit_test_reports/) describe duplicate test names, fields the viewer ignores and the separate job exit status. Test with two target results that would otherwise have identical names. If converting from NUnit, verify the conversion too. Don’t assume the original labels survive.
- **Run to attempt.** [GitHub Actions variables](https://docs.github.com/en/actions/reference/workflows-and-actions/variables) distinguish `GITHUB_RUN_ID`, which survives a rerun, from `GITHUB_RUN_ATTEMPT`, which changes. The [workflow jobs API](https://docs.github.com/en/rest/actions/workflow-jobs) can list jobs for one attempt. A workflow rerun and a test retry inside a job are different events.
- **Shard to worker.** [Kubernetes indexed Jobs](https://kubernetes.io/docs/concepts/workloads/controllers/job/) can start multiple Pods for one index. The controller counts the first successful completion for that index. That rule doesn’t establish which game package a test exercised.
- **Retry to verdict.** [Playwright retries](https://playwright.dev/docs/test-retries) classify a failure followed by a pass as flaky. That preserves a distinction a last-result display loses. It doesn’t diagnose the cause of a [flaky test](../flaky.md).

These are separate documented behaviors, not a tested integration or a required toolchain.

[When a timestamp cursor skips records](https://guykisel.github.io/knowledge/cursor/) · [Comparing lists when totals agree](https://guykisel.github.io/knowledge/counts/)
