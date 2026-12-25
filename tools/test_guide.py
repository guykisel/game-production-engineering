# SPDX-License-Identifier: MIT
import io
from contextlib import redirect_stdout
from pathlib import Path
import unittest
from unittest.mock import patch

import guide


def capture(fn, *args):
    with redirect_stdout(io.StringIO()) as output:
        fn(*args)
        return output.getvalue()


class EditorialReports(unittest.TestCase):
    def test_draft_notice_is_not_prose_or_evidence(self):
        article = guide.Article(
            '# Title\n\n> <span data-search-exclude>**AI-generated** · Edits welcome. '
            '[Edit this page on GitHub](https://github.com/guykisel/'
            'game-production-engineering/edit/main/docs/game/example.md)</span>\n\nBody.')
        self.assertTrue(article.draft)
        self.assertEqual(article.prose, ['Body.'])
        self.assertFalse(article.sources)
        self.assertFalse(guide.Article('About an AI-generated draft.').draft)

    def test_readability_uses_visible_prose(self):
        page = guide.Article('# Title\n\n[One](test.md) two. `omitted` Three!\n\n'
                             '| Term |\n| --- |\n| Ignored |')
        score, count, sentences = guide.readability(page)
        self.assertEqual((count, sentences), (3, 2))
        self.assertAlmostEqual(score, 4.71 * 11 / 3 + 0.75 - 21.43)
        self.assertIsNone(guide.readability(guide.Article('# No prose')))
        items = guide.Article('- Read [the details](details.md).\n- [Links](index.md)')
        self.assertEqual(items.prose, ['Read the details.'])

    def test_catalog_suggestions(self):
        corpus = {Path('concepts/index.md'): guide.Article('[Term](../terms/a.md#use)'),
                  Path('terms/a.md'): guide.Article('Listed.'),
                  Path('sources/index.md'): guide.Article('Index.'),
                  Path('sources/b.md'): guide.Article('Unlisted.'),
                  Path('game/c.md'): guide.Article('---\ntags: [Reference]\n---\nUnlisted.'),
                  Path('other.md'): guide.Article('Other.')}
        corpus[Path('other.md')] = guide.Article('[Other link](sources/b.md)')
        self.assertEqual(list(guide.catalog_gaps(corpus)),
                         [Path('sources/b.md'), Path('game/c.md')])
        corpus[Path('concepts/index.md')] = guide.Article(
            '[A](../terms/a.md#use) [B](../sources/./b.md) [C](../game/c.md)')
        self.assertFalse(list(guide.catalog_gaps(corpus)))

    def test_distinct_pages_and_plural(self):
        corpus = {Path('a.md'): guide.Article('Shader jobs. Shader jobs.'),
                  Path('b.md'): guide.Article('A shader job.'),
                  Path('sources/p.md'): guide.Article('Shader job.')}
        hits = dict(guide.candidates(corpus, 2))
        self.assertEqual(hits['shader job'], [Path('a.md'), Path('b.md')])
        self.assertFalse(guide.candidates(corpus, 3))

    def test_prose_and_references(self):
        page = guide.Article('''<!-- [secret](https://excluded.invalid/) -->
`discard` **visible** [term](local.md#heading)

```text
example
```

## References

[Source](https://example.org/)''')
        self.assertEqual(page.sources, {'https://example.org/'})
        self.assertEqual(page.links, {'local.md'})
        self.assertEqual(page.body, 'visible term')

    def test_longest_and_linked(self):
        corpus = {Path('terms/build.md'): guide.Article('---\ndefines: [build]\n---\n# Build'),
                  Path('game/inc.md'): guide.Article('---\ndefines: [incremental build]\n---\n# Incremental')}
        with patch('sys.stdin', io.StringIO('An incremental build.')):
            result = capture(guide.suggest, corpus, '-')
            self.assertIn('game/inc.md', result)
            self.assertNotIn('terms/build.md', result)
        with patch('sys.stdin', io.StringIO('[build](terms/build.md#test)')):
            self.assertNotIn('->', capture(guide.suggest, corpus, '-'))
        self.assertNotIn('build', dict(guide.candidates(corpus, 1)))

    def test_local_research_never_fetches(self):
        corpus = {Path('x.md'): guide.Article('[Cache hit](https://example.org/)')}
        with patch('guide.urlopen') as fetch:
            report = capture(guide.research, corpus, 'cache hit', False)
            fetch.assert_not_called()
            self.assertIn('https://example.org/', report)

    def test_review(self):
        corpus = {Path('a.md'): guide.Article('Shading. [Device](b.md)'),
                  Path('b.md'): guide.Article('Shading.')}
        report = capture(guide.review, corpus, 1)
        self.assertIn('a.md + b.md: shading', report)
        self.assertEqual(report.splitlines()[-1], 'a.md')

    def test_change_review(self):
        corpus = {Path('a.md'): guide.Article('Shading. [Device](b.md)'),
                  Path('b.md'): guide.Article('Shading.'),
                  Path('c.md'): guide.Article('Unrelated.')}
        report = capture(guide.review, corpus, 5, {Path('b.md')})
        self.assertIn('b.md -> a.md', report)
        self.assertNotIn('c.md', report)
        self.assertEqual(capture(guide.checklist, corpus).count('- [ ]'), 3)

    def test_guide_metadata(self):
        self.assertTrue(guide.definitions(guide.pages()))
