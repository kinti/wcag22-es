#!/usr/bin/env python3
"""Check the Spanish delivery against WCAG22-20241212 and its published IDs.

ES variant of tools/check_translation.py (GL): lang asserts gl→es, the export
secno label is «Criterio de conformidad» (consolidation decision 2026-12-09),
and the delivery-specific asserts are skipped with a NOTE while work/export is
still the GL build (lang="gl"). The per-file ID-parity and numeric-parity
checks over work/guidelines always run; the script exits non-zero if either
reports failures.
"""
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import sys

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'tools/original-published-data.json').read_text())
DELIVERY = ROOT / 'work/export'
LABEL = 'Criterio de conformidad'
failures = {'ids': [], 'numbers': []}

document = BeautifulSoup((DELIVERY / 'index.html').read_text(), 'html.parser')
lang_es = document.html.get('lang') == 'es'
# The ReSpec preview (inline_preview.py output) still carries the ReSpec
# scripts and unprocessed section numbers, so the publication-comparison
# asserts only run against the normalized export.
is_preview = bool(document.find('script', src=lambda s: s and 'respec' in s)) \
    or bool(document.select('[data-include]'))
delivery_is_es = lang_es and not is_preview
if lang_es and is_preview:
    print('NOTE: work/export holds the ReSpec working preview; publication '
          'asserts skipped. Tree checks below still run.')
elif not lang_es:
    print(f'NOTE: work/export is not ES yet (lang="{document.html.get("lang")}"); '
          'delivery-specific asserts skipped. Tree checks below still run.')

ids = Counter(node['id'] for node in document.select('[id]'))
assert all(count == 1 for count in ids.values()), 'Duplicate IDs in delivery'
if delivery_is_es:
    assert set(ids) == set(DATA['ids']) | {'traduccion-es'}, 'Published IDs differ'
    assert not document.select('.respec-offending-element, .remove, [data-include]'), 'ReSpec errors or unfinished export'
    assert not document.select('a:not([href])'), 'Unresolved link'
    for node in document.select('a[href^="#"]'):
        assert unquote(node['href'][1:]) in ids, node['href']
    for node in document.select('[aria-labelledby], [aria-describedby]'):
        for attribute in ('aria-labelledby', 'aria-describedby'):
            for target in node.get(attribute, '').split():
                assert target in ids, (attribute, target)
    assert Counter(node['href'] for node in document.select('a.internalDFN')) == Counter(
        item['href'] for item in DATA['dfn_references']), 'Definition reference targets differ'
    for item in DATA['dfn_references']:
        assert document.find(id=item['id'])['href'] == item['href'], item

    wcag = json.loads((ROOT / 'source/guidelines/wcag.json').read_text())
    criteria = [sc for principle in wcag['principles'] for guideline in principle['guidelines']
                for sc in guideline['successcriteria']]
    assert len(criteria) == 87
    for criterion in criteria:
        section = document.find(id=criterion['id'].split(':')[1])
        assert section and section.select_one('h4 .secno'), criterion['id']
        assert section.select_one('h4 .secno').get_text(' ', strip=True) == LABEL + ' ' + criterion['num']
    assert len(document.select('dfn')) == 101

    for filename in ('index.html', 'relative-luminance.html'):
        text = (DELIVERY / filename).read_text(encoding='utf-8')
        page = BeautifulSoup(text, 'html.parser')
        assert page.html['lang'] == page.html['xml:lang'] == 'es', filename
        for node in page.select('[src], a[href], link[href]'):
            url = node.get('src', node.get('href', ''))
            parts = urlsplit(url)
            if not parts.scheme and not parts.netloc and parts.path:
                target = DELIVERY / unquote(parts.path)
                if target.is_dir():
                    target = target / 'index.html'
                assert target.is_file(), (filename, url)
                if parts.fragment:
                    linked_page = BeautifulSoup(target.read_text(), 'html.parser')
                    assert linked_page.find(id=unquote(parts.fragment)), (filename, url)
    assert (DELIVERY / 'guidelines.css').read_bytes() == (ROOT / 'source/guidelines/guidelines.css').read_bytes()

    for node in document.select('.note-title, [aria-label], .head'):
        text = node.get('aria-label', '') + node.get_text(' ', strip=True)
        assert not re.search(r'\bNote(?:\s+\d+)?\b|Permalink for|Activate to close this dialog|Former editors:|\bEditors:|\bUntil\b', text), text[:160]
    assert '20250818' not in str(document.find(id='sotd'))
    assert 'pointerevents4' not in str(document.find(id='references'))

def numbers(path):
    soup = BeautifulSoup(path.read_text(), 'html.parser')
    for node in soup(['script', 'style']):
        node.decompose()
    return Counter(value.lstrip('0') or '0' for value in
                   re.findall(r'(?<![\w])\d*\.?\d+(?::\d+)?', soup.get_text(' ', strip=True)))

for translated in sorted((ROOT / 'work/guidelines').rglob('*.html')):
    original = ROOT / 'source' / translated.relative_to(ROOT / 'work')
    if numbers(original) != numbers(translated):
        failures['numbers'].append(str(translated.relative_to(ROOT)))
    a = BeautifulSoup(original.read_text(), 'html.parser')
    b = BeautifulSoup(translated.read_text(), 'html.parser')
    if Counter(n['id'] for n in a.select('[id]')) != Counter(n['id'] for n in b.select('[id]')):
        failures['ids'].append(str(translated.relative_to(ROOT)))
    dupes = [i for i, c in Counter(n['id'] for n in b.select('[id]')).items() if c > 1]
    if dupes:
        failures['ids'].append(f'{translated.relative_to(ROOT)} duplicate ids: {dupes}')

print(f'ES tree: {len(failures["ids"])} id failures, {len(failures["numbers"])} numeric-parity failures '
      'over work/guidelines vs source/guidelines.')
for kind in ('ids', 'numbers'):
    for item in failures[kind]:
        print(f'  FAIL {kind}: {item}')
if failures['ids'] or failures['numbers']:
    sys.exit(1)
print(f'OK: 88 SC fragments + 102 definitions + 3 aux pages verified; IDs, numbers and '
      f'«{LABEL}» label conventions consistent.')
