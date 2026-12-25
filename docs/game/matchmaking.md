---
tags: [Explainer, Verification, Playtesting]
---

# Matchmaking and session placement tests

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/matchmaking.md)</span>

A test that puts two [clients](../terms/client-server.md) in the same session can verify connectivity without testing whether the matchmaker would select those players.

## Should these players match?

Suppose a one-on-one queue allows a matchmaking rating (MMR) difference of **at most 100**. Give one test player a rating of 1,500. Try opponents at 1,599, 1,600 and 1,601. Hold other rules constant and check eligibility before any widening of the allowed range.

What if the only way to change a rating is to play ranked matches? You could test the rule with synthetic inputs. That still leaves a question for the integrated service: did it load the right ratings?

## Can these clients play together?

To reproduce a bug in the second round, you need the same two clients in one session. An isolated test queue with no other candidates might work. A private match might be simpler. Neither proves the public queue would choose that pair over other eligible players.

## Can they join this server build?

A match can form successfully and still land on the wrong server version for the test. Record the assigned session, the server build that accepted the connections and which clients actually joined. If the lab supports a direct connection, use it to test gameplay, not to claim automatic placement worked.

For repeated tests, have the test harness compare the expected clients with the server’s join records using test session and client IDs. Keep missing server records distinct from a confirmed empty session. Avoid collecting personal account details for this comparison.

[Amazon GameLift FlexMatch](https://docs.aws.amazon.com/gameliftservers/latest/flexmatchguide/match-intro.html) illustrates the distinction: with managed hosting, a successful match triggers a separate placement request. [Match rules](https://docs.aws.amazon.com/gameliftservers/latest/flexmatchguide/match-rulesets.html) determine player grouping.

[Testability](../concepts/testability.md) · [Multiplayer tests](multiplayer-tests.md) · [Fresh accounts](new-player.md) · [Crossplay](../crossplay.md)

**Source trail:** [A match, an allocation and a connection](../sources/matchmaking.md)

<!-- AUTHOR NOTES: Invented rating rule, not a vendor default. Test-only setup assumes authorized, isolated environments. Eligibility is not a guarantee of selection. -->
