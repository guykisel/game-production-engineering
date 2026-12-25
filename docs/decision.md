---
tags: [Explainer, Systems, Measurement, Economics]
---

# Choosing a production improvement

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/decision.md)</span>

Compare possible changes by the result they would improve. For a failed check, the main delay may be notification or diagnosis rather than execution.

Pick one [symptom](cases.md#what-can-i-check-first) or one row of the [maturity matrix](maturity.md). Work through the questions below. Stop if the current behavior is good enough. A decision to leave it alone is useful if you know what would make you reconsider.

If the problem is still vague, [follow one attempt](practice/investigate.md). If you already have a conclusion, [try to overturn it](practice/evidence.md#what-could-change-my-mind) before committing time.

## Decision record

Copy these prompts into your own notes or use the browser worksheet. The worksheet keeps entries on this page only. **Download before leaving.** Continue in your own editor at the follow-up. Keep credentials, private logs and sensitive operational details out of the form.

1. **Observe.** Who needs what, by when? Record the current result, the target, the time period and what you couldn’t observe.
2. **Identify possible causes.** List the explanations that fit the evidence and would change the choice of action.
3. **Diagnose.** Compare an ordinary case with a bad one. Record which explanations the observations support or rule out.
4. **Compare alternatives.** Include doing nothing. What benefit, effort, upkeep and risk do you expect for each option? Which assumption could reverse the choice?
5. **Invest.** Choose the smallest useful change. Who will try it, what’s the effort limit and how will you undo it?
6. **Verify.** Before starting, choose a success measure and something that mustn’t get worse. Later, record the actual results, including failures and missing observations.
7. **Reassess.** Who will review the result, and when? Keep, change, revert or stop? What should you observe next?

## Try the numbers

For a change meant to save **active investigation time**, compare equally valued hours over the same period. It takes 48 useful diagnoses to repay 12 hours of work at 15 minutes saved each. At 72 diagnoses, that’s 18 hours saved and six hours ahead. A smaller fix that costs four hours and saves five minutes in each of those cases leaves you two hours ahead. At 24 cases, the original fix leaves you six hours behind.

**Net hours = useful cases × minutes saved per case ÷ 60 − implementation and upkeep hours.** Count [distinct investigations](value.md), not log messages. Don’t count unattended waits as labor or use this calculation to waive a safety requirement.

## A completed round

This hypothetical team wants actionable answers sooner. Here’s how its thinking changes over two weeks.

1. **Observe.** In ten [preflight](preflight.md) failures last week, six took more than ten minutes from check completion to identifying the affected target. The team wants at most two in ten. It hasn’t measured time to fix the defect.
2. **Identify possible causes.** The [delay after completion](loop.md) could come from late notification or missing information in the alert. A faster check would not reduce either delay.
3. **Diagnose.** In one quick case, the author saw the target in the alert. In four of the six slow cases, the author saw the alert promptly but opened several logs to identify the target. The other two alerts sat unread.
4. **Compare alternatives.** Leave it alone, reroute alerts, or add the failed target and a link to the relevant log. Rerouting might help two cases. Improving the message might help four. With one week of evidence, neither estimate is a forecast.
5. **Invest.** The build engineer spends up to two hours on the message for one job type. Keep the old template available. Don’t change recipients or put private log contents in the alert.
6. **Verify.** The next week, three of ten comparable failures took over ten minutes. All ten messages identified the right target, the guardrail the team chose in advance. Two of the three late messages sat unread again. The result improved but missed the goal. Two small samples don’t prove why.
7. **Reassess.** At Friday’s review the team keeps the message and gives the next investigation to the person maintaining notifications. Next question: when a job is retried, does the alert still reach the original author? Check delivery and acknowledgement separately.

## Try another decision

- **We want to run a second playtest.** [Would buying more kits help?](working/investment.md)
- **A playtest keeps starting late.** Was the candidate [waiting for a worker](workers.md), or did it [miss the scheduled build](game/assessment.md)? Compare adding capacity with changing the trigger. Check for displaced release work.
- **Someone wants to profile C++.** [Would the user actually finish sooner?](game/profiling-builds.md) Check for a parallel cook and remote queue time before buying a faster compiler machine.
- **A release needs urgent access.** [Is the problem who can approve, or what the job can publish?](game/live-access.md) Test the allowed and denied paths in an authorized rehearsal. Don’t weaken a required control to hit a deadline.

[Revisit the capability you assessed](maturity.md) · [The XY problem](concepts/xy-problem.md) · [Check the workload mix](mix.md)

<!-- AUTHOR NOTES: The 12-hour calculator example and two-hour notification pilot are separate. Neither is a measured industry rate. -->
