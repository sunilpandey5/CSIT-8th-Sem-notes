"""Build past-question files for one subject from its past-questions/_config.py.

Usage:
    python _tools/build_pq.py "<subject folder>"

Inputs:
    <subject>/past-questions/_config.py      papers, marks, CLASSIFY, CLUSTERS (hand-edited)
    <subject>/past-questions/_hamrocsit.json new-course papers (from fetch_hamrocsit.py)

Outputs:
    past-questions/<paper>.md, old-<year>.md   one file per paper, every question unit-tagged
    past-questions/_out-of-syllabus.md         old-course questions on topics no longer in the syllabus
    past-questions/_questions.json             flat list used by the artifact builder
    <UNIT_FILE> auto-section                   "Past Exam Questions" between the marker comments

The repeat logic: questions listed together in CLUSTERS are "the same question".
A cluster asked in N distinct papers is shown once, with (N-1) stars and every year.
"""
import html as htmlmod
import importlib.util
import json
import pathlib
import re
import sys

subject = pathlib.Path(sys.argv[1])
pq = subject / 'past-questions'

spec = importlib.util.spec_from_file_location('cfg', pq / '_config.py')
cfg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cfg)

MARKER = '<!-- past-questions-auto-section -->'
# Subject-specific wording (defaults = Advanced Database, the first subject built).
OLD_DESC = getattr(cfg, 'OLD_DESC', '7th-semester ADBMS syllabus')
OLD_CODE = getattr(cfg, 'OLD_CODE', 'CSc.401, 7th-semester ADBMS')
NEW_CODE = getattr(cfg, 'NEW_CODE', 'CSC475')
OLD_SPAN = getattr(cfg, 'OLD_SPAN', '2069–2077')
NEW_SPAN = getattr(cfg, 'NEW_SPAN', '2079–2082 + Model Set')
NEW_ORDER = list(cfg.NEW_PAPERS)
OLD_ORDER = sorted(cfg.OLD_PAPERS, reverse=True)


def clean(s):
    # rawtitle is plain text with entities; never strip <...> after unescaping
    # (it would eat placeholders like <filename>).
    s = htmlmod.unescape(s)
    s = s.replace(' ', ' ').replace('�', '"')
    return re.sub(r'\s+', ' ', s).strip()


def short_group(g):
    return g.split()[-1] if g else ''


# ---------------------------------------------------------------- collect
questions = []   # flat list of dicts
# New-course text normally comes from hamrocsit. A subject with no hamrocsit bank (GIS) defines
# NEW_TEXT in _config.py instead, in the same shape: {paper: {'groups': [...], 'data': {qid: {'rawtitle': ...}}}}.
ham = getattr(cfg, 'NEW_TEXT', None) or json.loads((pq / '_hamrocsit.json').read_text(encoding='utf-8'))

used = set()
for key in NEW_ORDER:
    meta = cfg.NEW_PAPERS[key]
    paper = ham[key]
    marks = meta.get('marks') or []
    n = 0
    for gname, attempt, ids in paper['groups']:
        for hid in ids:
            n += 1
            # hamrocsit sometimes reuses one question id in two papers (Cloud: 36947 in 2079
            # and 2080). The later occurrence gets the id '<id>@<paper>'.
            qid = hid if hid not in used else f'{hid}@{key}'
            used.add(qid)
            questions.append({
                'qid': qid, 'paper': key, 'paper_title': meta['title'], 'course': 'new',
                'group': gname, 'group_short': short_group(gname), 'attempt': attempt,
                'num': str(n), 'text': clean(paper['data'][hid]['rawtitle']),
                'marks': marks[n - 1] if n - 1 < len(marks) else None,
                'link': paper['data'][hid].get('link', ''),
            })

for year in OLD_ORDER:
    meta = cfg.OLD_PAPERS[year]
    header = None
    for num, text, marks in meta['qs']:
        qid = f'o{year}-{num}'
        is_header = qid not in cfg.CLASSIFY
        if is_header:
            header = text
        questions.append({
            'qid': qid, 'paper': f'old-{year}', 'paper_title': f"{meta.get('title', year)} (old)", 'course': 'old',
            'group': '', 'group_short': '', 'attempt': meta['attempt'],
            'num': num, 'text': text, 'marks': marks, 'link': '',
            'header_only': is_header,
            'parent_text': header if (not is_header and re.match(r'\d+[a-z]$', num)) else None,
        })

real = [q for q in questions if not q.get('header_only')]
byid = {q['qid']: q for q in real}

# ---------------------------------------------------------------- validate
problems = []
for q in real:
    if q['qid'] not in cfg.CLASSIFY:
        problems.append(f"unclassified: {q['qid']} {q['text'][:60]}")
seen = {}
for ck, (_, ids) in cfg.CLUSTERS.items():
    for i in ids:
        if i not in byid:
            problems.append(f'cluster {ck}: unknown qid {i}')
        if i in seen:
            problems.append(f'qid {i} in two clusters: {seen[i]}, {ck}')
        seen[i] = ck
for i in cfg.CLASSIFY:
    if i not in byid:
        problems.append(f'CLASSIFY has unknown qid {i}')
if problems:
    print('\n'.join(problems))
    sys.exit('fix _config.py first')

for q in real:
    q['units'] = cfg.CLASSIFY[q['qid']]
    q['cluster'] = seen.get(q['qid'])


def label(q):
    g = f" {q['group']}" if q['group'] else ''
    m = f" [{q['marks']}]" if q['marks'] else ''
    return f"{q['paper_title']}{g}{m}"


def full_text(q):
    return f"{q['parent_text']} {q['text']}" if q.get('parent_text') else q['text']


def unit_tag(units):
    if units == [0]:
        return '_Not in current syllabus (old-course topic)_'
    tag = f'_Unit {units[0]}: {cfg.UNIT_NAMES[units[0]]}_'
    if len(units) > 1:
        tag += ' (also touches ' + ', '.join(f'Unit {u}' for u in units[1:]) + ')'
    return tag


# ---------------------------------------------------------------- per-paper md
def write_new(key):
    meta = cfg.NEW_PAPERS[key]
    qs = [q for q in real if q['paper'] == key]
    out = [f"# {cfg.SUBJECT} - {meta['title']} Question Bank\n", cfg.HEADER + '\n',
           '**Course:** NEW (current syllabus)  ']
    src = f"**Sources:** {cfg.HAMROCSIT.format(key=key)}"
    if meta.get('samriddhi'):
        src += f"; marks cross-checked with {cfg.SAMRIDDHI.format(file=meta['samriddhi'])}"
    out += [src, '\n---\n']
    group = None
    for q in qs:
        if q['group'] != group:
            group = q['group']
            out.append(f'## {group}')
            if q['attempt']:
                out.append(f"**{q['attempt']}**\n")
        m = f" `[{q['marks']}]`" if q['marks'] else ''
        out.append(f"### Q{q['num']}. {q['text']}{m}\n")
        out.append(unit_tag(q['units']) + '\n')
    (pq / f'{key}.md').write_text('\n'.join(out), encoding='utf-8')


def write_old(year):
    meta = cfg.OLD_PAPERS[year]
    out = [f"# {cfg.SUBJECT} - {meta.get('title', year)} Question Bank (OLD COURSE)\n", cfg.OLD_HEADER + '\n',
           f'**Course:** OLD ({OLD_DESC}; only some topics are still in the current course)  ',
           f"**Source:** {cfg.SAMRIDDHI.format(file=meta['file'])}\n", '---\n',
           f"**{meta['attempt']}**\n"]
    for q in [q for q in questions if q['paper'] == f'old-{year}']:
        m = f" `[{q['marks']}]`" if q['marks'] else ''
        if q.get('header_only'):
            out.append(f"### Q{q['num']}. {q['text']}{m}\n")
        elif q.get('parent_text'):
            out.append(f"- **({q['num'][-1]})** {q['text']} — {unit_tag(q['units'])}")
        else:
            out.append(f"### Q{q['num']}. {q['text']}{m}\n")
            out.append(unit_tag(q['units']) + '\n')
    (pq / f'old-{year}.md').write_text('\n'.join(out) + '\n', encoding='utf-8')


for k in NEW_ORDER:
    write_new(k)
for y in OLD_ORDER:
    write_old(y)

# out-of-syllabus list
oos = [q for q in real if q['units'] == [0]]
lines = [f'# {cfg.SUBJECT} - Old-course questions outside the current syllabus\n',
         f'These come from old-course ({OLD_CODE}) papers. Their topics are not in the',
         f'current {NEW_CODE} syllabus, so they are **not** used in the notes or the star ratings.\n']
for q in oos:
    lines.append(f"- **[{label(q)}]** {full_text(q)}")
lines.append('\n## Files on the source sites that were not used\n')
for name, why in cfg.DISCARDED:
    lines.append(f'- **{name}**: {why}')
(pq / '_out-of-syllabus.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


# ---------------------------------------------------------------- unit sections
def papers_of(ids):
    return list(dict.fromkeys(byid[i]['paper'] for i in ids))


def entries_for_unit(u):
    """Return (primary_entries, cross_entries). An entry is a cluster or a single question."""
    prim, cross, done = [], [], set()
    for q in real:
        if u not in q['units'] or q['qid'] in done:
            continue
        if q['cluster']:
            text, ids = cfg.CLUSTERS[q['cluster']]
            members = [byid[i] for i in ids]
            done.update(ids)
        else:
            text, members = full_text(q), [q]
            done.add(q['qid'])
        is_primary = any(m['units'][0] == u for m in members)
        if not is_primary:
            # Cross-reference: show only the members that actually touch this unit.
            members = [m for m in members if u in m['units']]
            if len(members) == 1:
                text = full_text(members[0])
        entry = {'text': text, 'members': members, 'count': len(papers_of([m['qid'] for m in members])),
                 'new': any(m['course'] == 'new' for m in members), 'cluster': q['cluster']}
        (prim if is_primary else cross).append(entry)
    key = lambda e: (-e['count'], not e['new'])
    return sorted(prim, key=key), sorted(cross, key=key)


def stars_for(count):
    """One star per repeat (asked N times -> N-1 stars); long runs are shortened."""
    r = count - 1
    return '★' * r if r <= 4 else f'★×{r}'


def fmt_entry(e, u):
    head = stars_for(e['count'])
    head = f"{head} " if head else ''
    years = ', '.join(dict.fromkeys(f"{m['paper_title']}{' ' + m['group_short'] if m['group_short'] else ''}" for m in e['members']))
    lines = [f"- {head}**{e['text']}** — _asked {e['count']}×: {years}_"]
    if len(e['members']) > 1:
        for m in e['members']:
            other = [x for x in m['units'] if x not in (u, 0)]
            o = f" _(also Unit {', '.join(map(str, other))})_" if other else ''
            lines.append(f"    - [{label(m)}] {full_text(m)}{o}")
    else:
        m = e['members'][0]
        other = [x for x in m['units'] if x not in (u, 0)]
        if other:
            lines[-1] += f" _(also Unit {', '.join(map(str, other))})_"
    return '\n'.join(lines)


unit_dump = {}
for u in cfg.UNIT_NAMES:
    prim, cross = entries_for_unit(u)
    unit_dump[u] = {'primary': prim, 'cross': cross}
    sec = [MARKER, '', '---', '', '## Past Exam Questions', '',
           f'_Every past question (new course {NEW_SPAN}, and on-syllabus old-course {OLD_SPAN}) '
           f'that maps to Unit {u}: {cfg.UNIT_NAMES[u]}._  ',
           '_Repeated questions are listed once. Each ★ = one extra time it was asked. '
           '"(old)" = old-course paper. Exact wordings are listed under each one._', '']
    if prim:
        sec += ['### Primary (this unit is the main topic)', ''] + [fmt_entry(e, u) for e in prim] + ['']
    if cross:
        sec += ['### Cross-references (main topic is another unit, but this unit is involved)', ''] + \
               [fmt_entry(e, u) for e in cross] + ['']
    sec += [MARKER, '']
    section = '\n'.join(sec)

    f = subject / cfg.UNIT_FILE.format(n=u)
    if f.exists():
        body = f.read_text(encoding='utf-8')
        if MARKER in body:
            body = re.sub(re.escape(MARKER) + r'.*?' + re.escape(MARKER) + r'\n?', section, body, flags=re.S)
        else:
            body = body.rstrip('\n') + '\n\n' + section
        f.write_text(body, encoding='utf-8')
    print(f'Unit {u}: {len(prim)} primary entries, {len(cross)} cross-refs')


def strip(e):
    return {'text': e['text'], 'count': e['count'], 'new': e['new'], 'cluster': e['cluster'],
            'members': [{k: m[k] for k in ('qid', 'paper', 'paper_title', 'course', 'group_short', 'marks', 'units')}
                        | {'text': full_text(m)} for m in e['members']]}


(pq / '_questions.json').write_text(json.dumps({
    'questions': real,
    'units': {u: {'primary': [strip(e) for e in d['primary']], 'cross': [strip(e) for e in d['cross']]}
              for u, d in unit_dump.items()},
}, indent=1, ensure_ascii=False), encoding='utf-8')

print(f'{len(real)} questions ({sum(q["course"] == "new" for q in real)} new, '
      f'{sum(q["course"] == "old" for q in real)} old, {len(oos)} out of syllabus)')
