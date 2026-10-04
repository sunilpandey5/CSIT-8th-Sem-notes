"""Fetch hamrocsit question-bank pages and parse them into _parsed.json.

Usage:
    python _tools/fetch_hamrocsit.py "<subject folder>" <hamrocsit-slug> <paper> [<paper> ...]
    e.g. python _tools/fetch_hamrocsit.py "advanced database" advanced-database 2079 2080 2081 2082 model-set

Writes:
    <subject>/past-questions/_sources/hamrocsit/_<paper>.html   (raw, git-ignored)
    <subject>/past-questions/_hamrocsit.json                    ({paper: {groups, data}})

Gotchas (see HOW-IT-WAS-BUILT.md): needs a browser User-Agent, follow redirects,
and named slugs (model-set) need a trailing slash.
"""
import json
import pathlib
import re
import sys
import urllib.request

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

subject = pathlib.Path(sys.argv[1])
slug = sys.argv[2]
papers = sys.argv[3:]

src_dir = subject / 'past-questions' / '_sources' / 'hamrocsit'
src_dir.mkdir(parents=True, exist_ok=True)


def fetch(paper):
    url = f'https://hamrocsit.com/semester/eight/{slug}/question-bank/{paper}/'
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8', errors='replace')


def parse(html_text):
    m = re.search(r'const qnbankdata\s*=\s*(\{.*?\});', html_text, re.S)
    data = json.loads(m.group(1)) if m else {}
    # Some papers write "<strong>Section A </strong>" (trailing space), so allow whitespace.
    parts = re.split(r'<strong>\s*((?:Group|GROUP|Section|SECTION)\s+[A-Z])\s*</strong>', html_text)
    groups = []
    for i in range(1, len(parts), 2):
        name = parts[i].title()
        block = parts[i + 1]
        attempt = re.search(r'<strong>(Attempt[^<]+)</strong>', block, re.I)
        ids = [d for d in dict.fromkeys(re.findall(r'data-id="(\d+)"', block)) if d in data]
        groups.append([name, attempt.group(1).strip() if attempt else '', ids])
    # Fallback: no group markers -> one block in data order
    if not groups and data:
        groups.append(['Questions', '', list(data)])
    # Drop ids already claimed by an earlier group (blocks can overlap in the sidebar)
    seen = set()
    for g in groups:
        g[2] = [d for d in g[2] if not (d in seen or seen.add(d))]
    return {'groups': groups, 'data': data}


out = {}
for p in papers:
    html_text = fetch(p)
    (src_dir / f'_{p}.html').write_text(html_text, encoding='utf-8')
    out[p] = parse(html_text)
    n = sum(len(g[2]) for g in out[p]['groups'])
    print(f'{p}: {len(out[p]["data"])} questions in JSON, {n} placed in groups '
          f'{[(g[0], len(g[2])) for g in out[p]["groups"]]}')

(subject / 'past-questions' / '_hamrocsit.json').write_text(
    json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
