# Contributing

Working draft for future collaboration. Not open for submissions yet.

## Fix a word

On GitHub, open the Markdown file in `docs/`, use the pencil, change the word and preview the diff.
Propose the change on a branch or fork and open a pull request. The title can be the whole explanation.
No issue, local setup, or template needed for a typo.

## Challenge a claim

A counterexample is useful even without replacement prose. Point to the sentence, say when it fails,
and include a public reference or a made-up example if possible. For instance, a spare build worker
cannot help a job still waiting for its inputs. Which kind of wait did the page mean?

Use only material you can share. No studio incidents, internal numbers, private links, screenshots or logs,
even in comments or review discussions. Label invented examples. Credit sources and distinguish assumptions from results.

## Add a page

Choose a [layer](GRAPH.md): external reference, game system or worked case. Link to the next layer using ordinary relative Markdown links.
Add the page to its layer’s index and `zensical.toml`. Label generated prose with a `> [!WARNING]` line followed by `> **Generated draft · needs rewrite**` below the title.
Choose one page type and the most useful topic tags from the [topic guide](docs/topics.md). Keep that marker on existing drafts when making small fixes. No generated HTML belongs in a pull request.

See the [preview instructions](README.md#optional-live-preview) if you want to try it locally.
If a check misreads a term, flag it for review rather than changing a correct spelling.
