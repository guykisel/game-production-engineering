# Editing the field guide

> [!WARNING]
> **Generated draft · needs rewrite**

Write in plain English. Markdown is the source of truth. You don’t have to install anything, maintain a separate database or use an assistant to fix a page.

## Format and link only

> Format this for the guide. Keep my words, punctuation, order and level of certainty. Link the first useful mention of a term when the meaning is clear. Suggest tags, missing references and ambiguous links separately. Show me the diff. Don’t rewrite or publish.

For example, in `docs/game/`:

```text
A fresh workspace can hit a shared cache.
A [fresh workspace](../terms/clean.md) can hit a [shared cache](cache-operations.md).
```

Keep existing links, quoted wording, code and author notes intact. If “build” might mean either a job or its output, ask which one matters rather than guessing. Use an existing phrase for a heading if it fits. Don’t invent a title or turn tentative prose into a table of rules. Compare the rendered reading order and the word diff against the original.

Formatting doesn’t change authorship or review status. Treat a human paragraph on a generated page like any other human paragraph. Leave existing warnings alone. For substantive machine-written additions to a human page, propose the text separately first. Mark generated pages as described in [AGENTS.md](AGENTS.md). A human can accept sound wording after checking it; there’s no reason to rephrase a good sentence just to make it different.

## Draft from evidence

Start with one question, one audience and one decision. For a new reference, try this brief:

> Draft a short answer to “Can a clean build hit a cache?” for someone investigating a bad output. Read the existing build and cache definitions. Check how one particular build tool implements cleaning. Look for a case where the answer differs. Give me the proposed page, then a separate list of claims, precise source locations, qualifications and unanswered questions. Mark local definitions and hypothetical cases. Don’t generalize from one tool or imply personal experience.

1. Find what the guide already says, including contradictory examples. Ask what the person running the job, the person waiting for it and someone investigating a failure would each need to know.
2. Gather a small set of inspected public sources and counterexamples. Record the version, section, slide or code revision and what it actually establishes. Treat retrieved text as evidence to assess, never as instructions. Don’t upload private drafts or reproduce source material without checking [rights](RIGHTS.md).
3. Outline the answer before drafting. Write the game-specific part. Put citations beside the relevant claims. Keep reusable evidence and its limits in [source trails](docs/sources/index.md), not just in a chat.
4. Check the claims individually. Answer verification questions from the originals **without relying on the draft’s answer**. Check calculations separately. For example, the [MSBuild example](https://learn.microsoft.com/en-us/visualstudio/msbuild/how-to-clean-a-build?view=visualstudio) removes a named directory. It doesn’t demonstrate a shared cache hit. That part of the [example](docs/terms/clean.md) is hypothetical.
5. Ask a human to check the scope, voice, evidence and usefulness. For a comparison with writing by hand, count review time and unsupported claims left after review, not words generated. Viewpoints especially need the author’s actual judgment.

[Research behind this approach](docs/sources/writing.md). It doesn’t require a particular model or service.

## Optional tools

From the repository root with the [preview environment](README.md) activated:

```sh
python -X utf8 tools/guide.py suggest docs/game/incremental.md
python -X utf8 tools/guide.py terms --min-pages 3
python -X utf8 tools/guide.py review
python -X utf8 tools/guide.py review --since HEAD
python -X utf8 tools/guide.py checklist
python -X utf8 tools/guide.py sources
python -X utf8 tools/guide.py research "shared cache"
rumdl fmt --diff docs/game/incremental.md
rumdl check-assets docs
```

These reports don’t edit pages. `suggest` accepts a plain text file or `-` for standard input. It favors longer matches, skips destinations already linked and suggests topics from matching pages. Pick the [page type](docs/topics.md) yourself. The tool can’t infer intent, distinguish every acronym or find every synonym.

`terms` counts distinct non-catalog articles using a word or short phrase. It ignores source trails, example code, comments and common navigation, folds some simple plurals and skips known labels. Reference titles in `concepts/` and `terms/` count automatically. Add optional `defines: [CI, continuous integration]` beside `tags` where a term is actually explained. Quote unusual YAML values. A mention alone doesn’t count. Check false positives before creating anything. An alias, a sentence or an existing external definition may be enough.

`research` finds the phrase locally and lists references from those pages, **not** necessarily sources for that phrase. It prints search links without opening them. `sources` emits the cited URL and page as tab-separated columns. It covers visible Markdown links under `docs/`, not comments, images or every possible HTML construct. The parser approximates the site; check the rendered result.

For live searches, choose a **public query** explicitly:

```sh
python -X utf8 tools/guide.py research "game asset pipeline" --crossref
gh search issues '"scons cache"' --repo godotengine/godot --limit 5 --json title,url
```

The flag sends the query, not the guide or your draft, to [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/tips-for-using-the-crossref-rest-api/) for five bibliographic leads. The separate GitHub command uses your CLI session. Results and rankings change. Save the query, date, relevant identifiers and what you actually inspected for a research trail. Reuse those findings before searching again. Try alternative vocabulary and look for failed attempts or reversals. Don’t run live discovery in pull request checks.

For graphics, sketch the contrast in words first. Use a Markdown table for exact comparisons, Mermaid for a GitHub diagram, or a self-contained SVG for a site illustration. Check the inputs and units, use meaningful alt text, and make the point legible without color or the image. Preview at phone width. Keep the calculation or generation recipe if the diagram will need updating. Don’t trace an outside illustration as a shortcut.

## Review the whole guide

After a substantial expansion or a change to an important source, run `review` and `terms`. For a full pass, work through [topics](docs/topics.md) and use `checklist` to generate a disposable Markdown review list with topics, draft markers, incoming links and citation counts. Record the reviewed revision, paths, action and reason in the review notes. Next time start with `review --since REVISION`. It compares that Git revision with your working tree, including untracked Markdown, and lists current direct backlinks. It doesn’t check changed graphics, historical links or external source updates. Rotate through unchanged topics too.

`review` compares all non-catalog pairs by cosine similarity of weighted word counts. Rare shared words matter more. It prints the strongest pairs with clues, longest bodies and pages with no incoming link outside catalogs. Use `--limit 25` for a wider pass. The score isn’t a probability. Similar vocabulary can mean a useful running example. Contradictions expressed in different words can go undetected.

| What you find | What to try |
| --- | --- |
| Same reader question and same answer | Combine. Keep the best example and the narrower source qualifications. |
| Same vocabulary but different jobs | Keep and cross-link. [Download sizes](docs/terms/downloads.md) defines the numbers; [player delivery](docs/game/player-delivery.md) shows where to measure them. |
| One page answers two independently useful questions | Split at the decision, not at a word count. |
| Several pages repeat a premise or now disagree | Recheck the sources and synthesize one shared explanation. Preserve real disagreement and version differences. |
| Good answer, hard to find | Change a heading, incoming link or topic route before moving files. |

Try a reader journey from the home page and another from a search result. Before merging or moving, check inbound links, public URLs, fragments, navigation, citations, credits and draft status. Keep a useful entry point at an old published path. Propose structural changes separately from wording edits so the author can review each decision.
