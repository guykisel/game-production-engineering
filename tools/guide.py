# SPDX-License-Identifier: MIT
"""Read-only editorial suggestions. Run with the guide's preview environment."""

import argparse
from collections import Counter, defaultdict
from html.parser import HTMLParser
from itertools import combinations
import json
from math import log, sqrt
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote, urlencode
from xml.etree import ElementTree as ET
from urllib.request import urlopen

import markdown
import yaml

DOCS = Path(__file__).resolve().parents[1] / 'docs'
# English glue words break phrases; this is a ranking aid, not a style rule.
STOP = set("""a about after again all already also an and another any are as at be been
before between both but by can could did different do does doesn't each enough even
every example find first five for from get gets gives has have here how if imagine
in instead into is it its just keep last let like make many may might minutes more
most much must need needs never new next no not nothing now of often on once one
only or other our out over related run runs same say second see should six so some
someone something still such suppose sure take than that the their then there these
they this those three through time to try two up us use using was we well what when
where whether which while who why will with without would you your""".split())
BLOCKS = {'p', 'th', 'td', 'li', 'pre', 'code', 'h1', 'h2', 'h3'}
SKIP = {'pre', 'code', 'script', 'style'}
CATALOGS = {'index', 'cases', 'topics', 'glossary', 'start'}


def words(text):
    return re.findall(r"[^\W_]+(?:[-'&][^\W_]+)*", text.replace('’', "'").casefold())


def key(text):
    return ' '.join(words(text))


class Article(HTMLParser):
    """Collect prose and outbound citations, not example code or reading lists."""

    def __init__(self, raw):
        super().__init__()
        self.meta = {}
        if raw.startswith('---\n') and '\n---\n' in raw[4:]:
            header, raw = raw[4:].split('\n---\n', 1)
            self.meta = yaml.safe_load(header) or {}
        self.text, self.sources, self.links = [], set(), set()
        self.skip = 0
        self.prose = []
        self.paragraph = None
        raw = re.sub(r'<!--.*?(?:-->|\Z)', '', raw, flags=re.S)
        raw, notices = re.subn(r'^> (?:<span data-search-exclude>)?\*\*AI-generated\*\* · Edits '
                               r'welcome\. \[Edit this page on GitHub\]\(https://github\.com/'
                               r'guykisel/game-production-engineering/edit/main/[^)\n]+\)(?:</span>)?$',
                               '', raw, flags=re.M)
        self.draft = bool(notices)
        self.feed(markdown.markdown(raw, extensions=['tables', 'fenced_code']))
        self.close()
        self.paragraphs = []
        for line in ''.join(self.text).splitlines():
            line = line.strip()
            if line in {'Background', 'Further reading', 'Related reading', 'References',
                        'Related questions', 'Used in', 'In the guide', 'Foundations',
                        'Worked examples'} or line.startswith('Source trail:'):
                break
            if line:
                self.paragraphs.append(line)
        self.body = '\n'.join(self.paragraphs)
        self.all_text = ''.join(self.text)

    def handle_starttag(self, tag, attrs):
        # Markdown emits tight list items without a paragraph wrapper.
        if tag in {'p', 'li'} and not self.skip:
            self.paragraph = []
        if tag == 'code' and self.paragraph is not None:
            self.paragraph.append(' ')
        if tag in SKIP:
            self.skip += 1
        if tag == 'a' and not self.skip:
            url = dict(attrs).get('href') or ''
            target = url.split('#')[0]
            if target.endswith('.md') and not target.startswith('/') and not re.search(r'[:\\]', target):
                self.links.add(target)
            if url.startswith(('https://', 'http://')):
                self.sources.add(url)
        if tag in BLOCKS:
            self.text.append('\n')

    def handle_endtag(self, tag):
        if tag in {'p', 'li'} and self.paragraph is not None:
            text = ' '.join(''.join(self.paragraph).split())
            if (text and ' · ' not in text and not text.startswith('Source trail:')
                    and (tag == 'p' or text.endswith(('.', '!', '?')))):
                self.prose.append(text)
            self.paragraph = None
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        if tag in BLOCKS:
            self.text.append('\n')

    def handle_data(self, text):
        if not self.skip:
            self.text.append(text)
            if self.paragraph is not None:
                self.paragraph.append(text)


def pages():
    return {p.relative_to(DOCS): Article(p.read_text(encoding='utf-8'))
            for p in sorted(DOCS.rglob('*.md'))}


def definitions(corpus):
    result = defaultdict(set)
    for path, page in corpus.items():
        names = page.meta.get('defines', [])
        if not isinstance(names, list) or not all(isinstance(n, str) and key(n) for n in names):
            raise ValueError(f'{path}: defines should be a list of terms')
        if path.parent.name in ('concepts', 'terms') and page.paragraphs and path.stem != 'index':
            names = [*names, page.paragraphs[0]]
        for term in names:
            result[key(term)].add(path)
    return result


def candidates(corpus, minimum):
    known = definitions(corpus)
    counts = defaultdict(set)
    for path, page in corpus.items():
        if path.stem in CATALOGS or path.parts[0] == 'sources':
            continue
        for line in page.paragraphs:
            if ' · ' in line:
                continue
            for part in re.split(r'[^\w\s’&\'-]', line):
                tokens = words(part)
                for i in range(len(tokens)):
                    for end in range(i + 1, min(i + 3, len(tokens)) + 1):
                        last = tokens[end - 1]
                        if last in STOP or last.isnumeric():
                            break
                        term = ' '.join(tokens[i:end])
                        if len(term) >= 2 and term not in known:
                            counts[term].add(path)
    # Fold simple plurals only when the singular is also attested or defined.
    for term in list(counts):
        if term.endswith('s') and term[:-1] in known:
            del counts[term]
        elif term.endswith('s') and term[:-1] in counts:
            counts[term[:-1]].update(counts.pop(term))
    return sorted(((term, sorted(paths)) for term, paths in counts.items()
                   if len(paths) >= minimum), key=lambda row: (-len(row[1]), row[0]))


def suggest(corpus, path):
    page = Article(sys.stdin.read()) if path == '-' else Article(Path(path).read_text(encoding='utf-8'))
    here = DOCS if path == '-' else Path(path).resolve().parent
    linked = {(here / link).resolve() for link in page.links}
    if path != '-':
        linked.add(Path(path).resolve())
    # Longest first: “incremental build” does not also request a link on “build”.
    names = definitions(corpus)
    pattern = '|'.join(re.escape(t) for t in sorted(names, key=lambda t: (-len(t), t)))
    matches = defaultdict(set)
    for line in page.paragraphs:
        for term in re.findall(r"(?<!\S)(?:" + pattern + r")(?!\S)", key(line)):
            for target in names.get(term, ()):
                matches[target].add(term)
    topics = Counter()
    for target, terms in sorted(matches.items()):
        topics.update(corpus[target].meta.get('tags', [])[1:])
        if (DOCS / target).resolve() not in linked:
            print(f'{", ".join(sorted(terms))} -> docs/{target.as_posix()}')
    print('Related topics (not page type):', ', '.join(t for t, n in topics.most_common(4)) or 'no matches')


def research(corpus, query, online):
    needle = key(query)
    if not needle:
        raise ValueError('Supply a search phrase')
    refs = defaultdict(list)
    for path, page in corpus.items():
        if any(f' {needle} ' in f' {key(s)} ' for s in page.all_text.splitlines()):
            print('docs/' + path.as_posix())
            for url in page.sources:
                refs[url].append(path)
    print('Reading leads from matching pages (not evidence for the query):')
    for url in sorted(refs, key=lambda u: (-len(refs[u]), u)):
        print(f'{url}  [{", ".join(p.as_posix() for p in refs[url])}]')
    print('GitHub issues:', 'https://github.com/search?' + urlencode({'type': 'issues', 'q': query}))
    print('Talks:', 'https://www.google.com/search?' + urlencode({'q': 'site:gdcvault.com/play/ ' + query}))
    if online:
        params = urlencode({'query.bibliographic': query, 'rows': 5, 'select': 'DOI,title'})
        url = 'https://api.crossref.org/works?' + params
        print('Crossref leads:', url)
        with urlopen(url, timeout=15) as response:
            for item in json.load(response)['message']['items']:
                title = (item.get('title') or ['Untitled'])[0]
                print(' '.join(title.split()), 'https://doi.org/' + item['DOI'])


def backlinks(corpus):
    incoming = defaultdict(set)
    for path, page in corpus.items():
        for link in page.links:
            target = (DOCS / path.parent / link).resolve()
            if target.is_relative_to(DOCS) and target != DOCS / path:
                incoming[target.relative_to(DOCS)].add(path)
    return incoming


def graph(corpus, focus=None, external=False):
    """GEXF 1.2 for Gephi and NetworkX. Export assertions, never inferred edges."""
    incoming = backlinks(corpus)
    selected = set(corpus)
    if focus is not None:
        if focus not in corpus:
            raise ValueError('Expected a guide Markdown file under docs/')
        selected = {focus} | incoming[focus] | {p for p in corpus if focus in incoming[p]}
    root = ET.Element('gexf', xmlns='http://www.gexf.net/1.2draft', version='1.2')
    network = ET.SubElement(root, 'graph', mode='static', defaultedgetype='directed')
    nodes = ET.SubElement(network, 'nodes')
    edges = ET.SubElement(network, 'edges')
    terms, urls = set(), set()
    definitions(corpus)  # Validate declared aliases, but don't infer any from headings.
    for path in sorted(selected):
        page = corpus[path]
        target = path.as_posix()
        title = page.paragraphs[0] if page.paragraphs else target
        ET.SubElement(nodes, 'node', id=target, label=title)
        for source in sorted(incoming[path] & selected):
            ET.SubElement(edges, 'edge', id=str(len(edges)), source=source.as_posix(),
                          target=target, label='links')
        for term in sorted(set(page.meta.get('defines', []))):
            identifier = 'term:' + quote(term, safe='')
            if term not in terms:
                ET.SubElement(nodes, 'node', id=identifier, label=term)
                terms.add(term)
            ET.SubElement(edges, 'edge', id=str(len(edges)), source=target,
                          target=identifier, label='defines')
        if external:
            for url in sorted(page.sources):
                if url not in urls:
                    ET.SubElement(nodes, 'node', id=url, label=url)
                    urls.add(url)
                ET.SubElement(edges, 'edge', id=str(len(edges)), source=target,
                              target=url, label='references')
    ET.indent(root)
    return ET.tostring(root, encoding='unicode')


def changed_since(revision):
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=DOCS.parent, encoding='utf-8')

    commit = git('rev-parse', '--verify', '--end-of-options', revision + '^{commit}').strip()
    changes = git('diff', '--no-renames', '--name-only', '-z', commit, '--', 'docs')
    new = git('ls-files', '--others', '--exclude-standard', '-z', '--', 'docs')
    return {Path(name).relative_to('docs') for name in (changes + new).split('\0')
            if name.endswith('.md')}


def checklist(corpus):
    incoming = backlinks(corpus)
    print('# Editorial review checklist\n')
    print('Can someone affected by the problem find a useful next step without maintaining '
          'the system? [Review both sides of the service](EDITING.md#review-without-rewriting).\n')
    for path, page in corpus.items():
        tags = ', '.join(page.meta.get('tags', [])) or 'untagged'
        status = 'marked draft' if page.draft else 'no draft marker'
        print(f'- [ ] [{path.as_posix()}](docs/{path.as_posix()}) — {tags}; '
              f'{status}; {len(incoming[path])} incoming; {len(page.sources)} references')


def review(corpus, limit, changed=None):
    incoming = backlinks(corpus)
    focus = set(corpus)
    if changed is not None:
        focus = changed.copy()
        print('Changed Markdown -> current direct backlinks')
        for path in sorted(changed):
            focus.update(incoming[path])
            print(path.as_posix(), '->', ', '.join(p.as_posix() for p in sorted(incoming[path])))
        if not changed:
            print('No Markdown changes.')
            return
    # Weight against the full corpus even for a focused review.
    vectors = {}
    for path, page in corpus.items():
        if path.stem not in CATALOGS:
            vectors[path] = Counter(t for t in words(page.body) if t not in STOP and len(t) > 2)
    frequency = Counter(t for counts in vectors.values() for t in counts)
    for path, counts in vectors.items():
        weights = {t: (1 + log(n)) * log(1 + len(vectors) / frequency[t])
                   for t, n in counts.items()}
        norm = sqrt(sum(v * v for v in weights.values())) or 1
        vectors[path] = {t: v / norm for t, v in weights.items()}
    pairs = []
    for (a, x), (b, y) in combinations(vectors.items(), 2):
        if a not in focus and b not in focus:
            continue
        overlap = sorted((x[t] * y[t], t) for t in x.keys() & y.keys())
        if overlap:
            pairs.append((-sum(v for v, t in overlap), a, b, overlap))
    print(len(corpus), 'pages;', sum(p.draft for p in corpus.values()), 'marked drafts')
    print('Compare: same reader question, or complementary pages?')
    for score, a, b, terms in sorted(pairs)[:limit]:
        print(f'{-score:.2f} {a.as_posix()} + {b.as_posix()}:',
              ', '.join(t for v, t in reversed(terms[-4:])))
    print('Longest bodies: more than one reader question?')
    sizes = sorted((-len(words(corpus[p].body)), p) for p in vectors if p in focus)
    for n, path in sizes[:limit]:
        print(f'{-n:4} {path.as_posix()}')
    print('No incoming link outside catalogs: another way in?')
    for path in vectors:
        if path in focus and not any(p.stem not in CATALOGS for p in incoming[path]):
            print(path.as_posix())


def split_sentences(paragraph):
    return re.split(r'[.!?]+(?:[”’"\')]*\s+|$)', paragraph)


def report_passages(corpus, limit):
    """Rank review leads, without assigning grades or diagnosing errors."""
    sentences, paragraphs, introductions = [], [], []
    for path, page in corpus.items():
        seen = set()
        for index, paragraph in enumerate(page.prose, 1):
            where = f'docs/{path.as_posix()} (prose {index})'
            paragraphs.append((len(words(paragraph)), where, paragraph))
            for sentence in split_sentences(paragraph):
                if count := len(words(sentence)):
                    sentences.append((count, where, sentence))
            # Keep case. A technical label is not necessarily unexplained.
            labels = set(re.findall(r'\b[A-Z][A-Z0-9]+\b', paragraph)) - seen
            if labels:
                seen.update(labels)
                text = ', '.join(sorted(labels)) + ': ' + paragraph
                introductions.append((len(labels), where, text))
    print('Review prompts only. Excerpts omit code; verify the Markdown before editing.')
    for title, rows in [('Sentence words', sentences), ('Paragraph words', paragraphs),
                        ('New uppercase labels within a page', introductions)]:
        print(title)
        for count, where, text in sorted(rows, key=lambda row: -row[0])[:limit]:
            print(f'{count:4} {where}\n     {text}')


def readability(page):
    """ARI estimate for prose, with counts to show small samples. No cutoffs."""
    sentences = [words(s) for p in page.prose for s in split_sentences(p)]
    count = sum(map(len, sentences))
    if not count:
        return None
    chars = sum(c.isalnum() for s in sentences for w in s for c in w)
    n = sum(bool(s) for s in sentences)
    return 4.71 * chars / count + 0.5 * count / n - 21.43, count, n


def report_readability(corpus, limit):
    print('Estimated ARI | words | sentences | page (advisory only)')
    scores = [(score, p) for p, a in corpus.items() if (score := readability(a))]
    for (ari, count, sentences), path in sorted(scores, reverse=True)[:limit]:
        print(f'{ari:13.1f} {count:7} {sentences:11}   docs/{path.as_posix()}')


def catalog_gaps(corpus):
    catalog = Path('concepts/index.md')
    listed = {(DOCS / catalog.parent / link).resolve() for link in corpus[catalog].links}
    for path, page in corpus.items():
        reference = page.meta.get('tags', [])[:1] == ['Reference']
        section = path.parts[0] in {'concepts', 'terms', 'sources'} and path.name != 'index.md'
        if (reference or section) and (DOCS / path).resolve() not in listed:
            yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    scores = commands.add_parser('readability', help='approximate English ARI for prose paragraphs')
    scores.add_argument('--limit', type=int, default=15, help='maximum rows per group')
    scores.add_argument('--passages', action='store_true', help='show long passages and first uses of uppercase labels instead of ARI')
    scores.add_argument('page', nargs='?', type=Path, help='optionally restrict to a guide file under docs/')
    network = commands.add_parser('graph', help='print links and explicit definitions as GEXF')
    network.add_argument('--external', action='store_true', help='include linked URLs without fetching them')
    network.add_argument('page', nargs='?', type=Path, help='restrict to a page and its direct neighbors')
    commands.add_parser('catalog', help='suggest unlisted references for the concept catalog')
    terms = commands.add_parser('terms', help='rank possible gaps by distinct pages')
    terms.add_argument('--min-pages', type=int, default=3)
    terms.add_argument('--limit', type=int, default=15, help='rows per group')
    scan = commands.add_parser('review', help='shortlist overlap, long pages and isolated pages')
    scan.add_argument('--limit', type=int, default=10)
    scan.add_argument('--since', metavar='REV', help='focus on Markdown changes and direct backlinks')
    commands.add_parser('checklist', help='emit a Markdown review list for the repository root')
    commands.add_parser('sources', help='outbound URLs and citing pages, tab-separated')
    draft = commands.add_parser('suggest', help='suggest links and topics without editing')
    draft.add_argument('path', help='Markdown or plain text file, or - for stdin')
    find = commands.add_parser('research', help='find existing pages, references and search links')
    find.add_argument('query')
    find.add_argument('--crossref', action='store_true', help='send this explicit query to Crossref')
    args = parser.parse_args()
    if getattr(args, 'limit', 1) < 1 or getattr(args, 'min_pages', 1) < 1:
        parser.error('Counts must be positive')
    try:
        corpus = pages()
        if args.command == 'readability':
            if args.page:
                path = args.page.resolve().relative_to(DOCS)
                if path not in corpus:
                    parser.error('Expected a guide Markdown file under docs/')
                corpus = {path: corpus[path]}
            if args.passages:
                report_passages(corpus, args.limit)
            else:
                report_readability(corpus, args.limit)
        elif args.command == 'graph':
            focus = args.page.resolve().relative_to(DOCS) if args.page else None
            print(graph(corpus, focus, args.external))
        elif args.command == 'catalog':
            for path in catalog_gaps(corpus):
                print('Consider adding to docs/concepts/index.md:', 'docs/' + path.as_posix())
        elif args.command == 'terms':
            rows = candidates(corpus, args.min_pages)
            for phrase, label in [(True, 'Phrases'), (False, 'Words')]:
                print(label, '(pages and up to three examples)')
                group = [r for r in rows if (' ' in r[0]) == phrase]
                for term, paths in group[:args.limit]:
                    print(f'{len(paths):3} {term:26}', ', '.join(p.as_posix() for p in paths[:3]))
        elif args.command == 'review':
            review(corpus, args.limit, changed_since(args.since) if args.since else None)
        elif args.command == 'checklist':
            checklist(corpus)
        elif args.command == 'sources':
            for url, path in sorted((u, p) for p, page in corpus.items() for u in page.sources):
                print(url, path.as_posix(), sep='\t')
        elif args.command == 'suggest':
            suggest(corpus, args.path)
        else:
            research(corpus, args.query, args.crossref)
    except (OSError, ValueError, yaml.YAMLError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
