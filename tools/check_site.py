# SPDX-License-Identifier: MIT
"""Check the clean Zensical output against the Markdown tree, without a server."""

import json
import re
from pathlib import Path


def route(path):
    path = path.parent if path.name == 'index.md' else path.with_suffix('')
    return '' if not path.parts else path.as_posix() + '/'


def check_worksheet(site):
    page = (site / 'decision/index.html').read_text(encoding='utf-8')
    matrix = (site / 'maturity/index.html').read_text(encoding='utf-8')
    for asset in ('decision.js', 'decision.css'):
        path = site / 'assets' / asset
        if not path.stat().st_size or any(f'assets/{asset}' not in s for s in (page, matrix)):
            raise ValueError(f'Missing worksheet asset: {asset}')
    # The browser pairs the two ordered lists. Preserve the printable version too.
    for anchor in ('decision-record', 'a-completed-round'):
        section = page.partition(f'id="{anchor}"')[2].split('<h2', 1)[0]
        if '<ol>' not in section or section.count('<li>') != 7:
            raise ValueError(f'Expected seven worksheet steps in {anchor}')
    if 'id="try-the-numbers"' not in page or 'id="how-to-use-the-matrix"' not in matrix:
        raise ValueError('Missing calculator or matrix heading')
    names = re.findall(r'<tr>\s*<td><a [^>]+>([^<]+)</a>', matrix)
    if not names or len(names) != matrix.count('<td>') // 4 or '/decision/' not in matrix:
        raise ValueError('Check worksheet links for maturity rows')


def check(root):
    docs = root / 'docs'
    site = root / 'site'
    sources = {route(p.relative_to(docs)): p for p in docs.rglob('*.md')}
    expected = set(sources)
    index = json.loads((site / 'search.json').read_text(encoding='utf-8'))
    actual = {item['location'].split('#')[0] for item in index['items']}
    if '' not in expected or expected != actual:
        raise ValueError(f'Search coverage: missing {sorted(expected - actual)}, '
                         f'unexpected {sorted(actual - expected)}')
    if any('Edits welcome. Edit this page on GitHub' in item.get('text', '')
           for item in index['items']):
        raise ValueError('Draft notice in search results')
    if not (site / 'assets/search-help.js').stat().st_size:
        raise ValueError('Missing search help')
    for slug in sorted(expected):
        page = site / slug / 'index.html'
        if not page.is_file() or not page.stat().st_size:
            raise ValueError(f'Missing or empty: {page}')
        html = page.read_bytes()
        if b'assets/search-help.js"' not in html:
            raise ValueError(f'Missing search help on {page}')
        source = sources[slug]
        raw = source.read_text(encoding='utf-8')
        if '**AI-generated** · Edits welcome.' in raw:
            edit = ('https://github.com/guykisel/game-production-engineering/edit/main/'
                    + source.relative_to(root).as_posix())
            notice = ('> <span data-search-exclude>**AI-generated** · Edits welcome. '
                      f'[Edit this page on GitHub]({edit})</span>')
            if (not re.search(r'^# [^\n]+\n\n' + re.escape(notice) + r'$', raw, re.M)
                    or raw.count(notice) != 1
                    or '<strong>AI-generated</strong> · Edits welcome.'.encode() not in html
                    or f'href="{edit}">Edit this page on GitHub</a>'.encode() not in html):
                raise ValueError(f'Check draft notice and edit destination: {source}')
        if (b'href="https://creativecommons.org/licenses/by/4.0/"' not in html
                or b'/blob/main/LICENSE.md"' not in html):
            raise ValueError(f'Missing guide license or scope link: {page}')
    check_worksheet(site)
    for path in site.rglob('*'):
        if path.suffix not in {'.html', '.json'}:
            continue
        content = path.read_bytes()
        if any(marker in content for marker in (b'AUTHOR NOTES', b'GUIDE REQUEST:', b'GUIDE REVIEW:')):
            raise ValueError(f'Editorial notes exposed in {path}')
    print(f'{len(expected)} pages built and indexed; no editorial note markers found.')


if __name__ == '__main__':
    check(Path(__file__).resolve().parents[1])
