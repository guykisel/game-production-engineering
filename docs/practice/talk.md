---
tags: [Explainer, Collaboration, Playtesting]
defines: [Don’t ask to ask]
---

# Reporting a problem to another team

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/talk.md)</span>

State the observed result, the expected result, the deadline and the help needed. A request for a decision needs different information from a request to investigate.

Suppose the warning before a bridge collapses changed. The playtest starts at 2 p.m. One kit still shows the old cue.

> The new cue is in the editor, but kit B still plays the old one. We need to decide by 1:45 whether to use both kits. Can someone help me compare the content versions on A and B? I haven’t checked which pack B mounted yet.

That’s the idea behind [Don’t Ask to Ask](https://dontasktoask.com/): in a shared help channel, give people enough to start rather than waiting for someone to answer “Any build experts around?” It’s still reasonable to ask for a private conversation or a safe place to share sensitive evidence.

If you’ve already spent two hours trying to get unstuck, say when the problem first appeared and what you tried. If you’re answering, ask about [the time before the ticket](before-support.md) before suggesting another rebuild. A complete diagnosis isn’t a prerequisite for asking for help.

[Asking for a workflow improvement without prescribing the solution](../working/blocked.md#asking-for-a-workflow-improvement)

## Same observation, different conversations

These are opening lines, not assumptions about job titles. Ask what the other person is working on and adapt.

| If you’re talking with… | You might ask… |
| --- | --- |
| A gameplay engineer | Can we tell whether the new trigger fired on kit B, independently of the effect it played? |
| An artist or technical artist | Could you show me what changed in the cue and how to recognize the right version on the console? |
| A designer or game director | If we only have yesterday’s version, which design question could we still answer? |
| QA | Can we reproduce this from the same checkpoint on both kits? What versions did each load? |
| A producer | If only A is ready by 1:45, can we run smaller groups or should we move the session? |
| A manager | We’ve lost time to this twice. Can we spend half a day recording loaded versions, and what would we put off? |
| A technical director | Should we require the client to report mounted content versions across all targets, or first try it on this one? |
| A services engineer | Could these accounts be getting different event configurations? Can we compare the effective versions? |
| An infrastructure or release engineer | Can we follow the intended package from upload to installation on B? Where does the record stop? |

Don’t send all nine messages. Pick the next question that could change what you do. Tell the person who reported the problem what you found or when you’ll have another update. If the same problem keeps returning, [bring the next decision to planning](raise.md). “B had an older content pack. We updated it and saw the new cue. Can you confirm it’s the one you wanted to test?”

[Where the communication advice comes from](../sources/people.md) · [Find the right person](stakeholders.md) · [Trace stale content](../game/stale-content.md) · [Playtest build readiness](../playtest.md)
