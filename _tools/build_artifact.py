"""Assemble one chapter artifact: shared template + hand-written body + generated past questions.

Usage:
    python _tools/build_artifact.py "<subject folder>" <unit number>
    python _tools/build_artifact.py "<subject folder>" hub      # subject index page from <SHORT>-hub.body.html

Reads:
    _tools/artifact_template.html
    <subject>/artifacts/src/<SHORT>-Unit-<n>.body.html   hand-written notes (first line: <!-- title: ... -->)
    <subject>/past-questions/_questions.json             from build_pq.py
    <subject>/past-questions/_config.py                  SHORT, SUBJECT, UNIT_NAMES
Writes:
    <subject>/artifacts/<SHORT>-Unit-<n>.html            the file that gets published
"""
import html
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
subject = pathlib.Path(sys.argv[1])
unit = sys.argv[2]

spec = importlib.util.spec_from_file_location('cfg', subject / 'past-questions' / '_config.py')
cfg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cfg)

if unit == 'hub':
    # Subject index page: same template, no past-questions section.
    body = (subject / 'artifacts' / 'src' / f'{cfg.SHORT}-hub.body.html').read_text(encoding='utf-8')
    title = re.search(r'<!--\s*title:\s*(.*?)\s*-->', body).group(1)
    page = (ROOT / 'artifact_template.html').read_text(encoding='utf-8')
    page = re.sub(r'<section class="topic pq" id="past-questions">.*?</section>\n?', '', page, count=1, flags=re.S)
    page = page.replace('{{TITLE}}', html.escape(title))
    page = page.replace('{{BODY}}', re.sub(r'<!--\s*title:.*?-->\n?', '', body, count=1))
    page = page.replace('{{FOOTER}}', f'{cfg.SUBJECT} · BSc CSIT 8th semester (TU) · chapter notes index.')
    out = subject / 'artifacts' / f'{cfg.SHORT}-hub.html'
    out.write_text(page, encoding='utf-8')
    print(f'wrote {out} ({len(page) // 1024} KB)')
    sys.exit(0)

body = (subject / 'artifacts' / 'src' / f'{cfg.SHORT}-Unit-{unit}.body.html').read_text(encoding='utf-8')
title = re.search(r'<!--\s*title:\s*(.*?)\s*-->', body).group(1)
data = json.loads((subject / 'past-questions' / '_questions.json').read_text(encoding='utf-8'))
entries = data['units'][unit]


def stars(count):
    r = count - 1
    if r <= 0:
        return '<span class="st s0">once</span>'
    s = '★' * r if r <= 4 else f'★×{r}'
    return f'<span class="st" title="asked {count} times">{s}</span>'


def section_of(e):
    groups = {m['group_short'] for m in e['members'] if m['course'] == 'new'}
    if 'A' in groups:
        return 'A'
    if 'B' in groups:
        return 'B'
    return 'old'


def year_chip(m):
    g = f" {m['group_short']}" if m['group_short'] else ''
    cls = 'yr old' if m['course'] == 'old' else 'yr'
    mk = f" · {m['marks']}" if m['marks'] else ''
    return f'<span class="{cls}">{html.escape(m["paper_title"])}{g}{html.escape(mk)}</span>'


def render(e, cross=False):
    rep = ' rep' if e['count'] > 1 else ''
    chips = ''.join(year_chip(m) for m in e['members'])
    out = [f'<li class="pqi{rep}"><div class="q">{stars(e["count"])}<span>{html.escape(e["text"])}</span></div>',
           f'<div class="yrs">{chips}</div>']
    if len(e['members']) > 1:
        items = ''.join(
            f'<li><span class="mono">{html.escape(m["paper_title"])}{" " + m["group_short"] if m["group_short"] else ""}</span> '
            f'{html.escape(m["text"])}</li>' for m in e['members'])
        out.append(f'<details><summary>Exact wording in each paper</summary><div class="ans"><ul>{items}</ul></div></details>')
    out.append('</li>')
    return ''.join(out)


blocks = []
labels = {
    'A': ('Long questions', 'asked in Group/Section A (10 marks) of a new-course paper'),
    'B': ('Short questions', 'asked in Group/Section B (5 marks) of a new-course paper'),
    'old': ('Old-course only', f"asked only in the old {getattr(cfg, 'OLD_CODE', '7th-sem ADBMS')} papers "
                               f"({getattr(cfg, 'OLD_SPAN', '2069–2077')}); topic still in your syllabus"),
}
for key in ('A', 'B', 'old'):
    es = [e for e in entries['primary'] if section_of(e) == key]
    if es:
        h, sub = labels[key]
        blocks.append(f'<h3>{h} <small>{sub}</small></h3><ul class="pqlist">' + ''.join(render(e) for e in es) + '</ul>')
if entries['cross']:
    blocks.append('<h3>Also related <small>main topic is in another unit, but part of it comes from here</small></h3>'
                  '<ul class="pqlist">' + ''.join(render(e, True) for e in entries['cross']) + '</ul>')

all_members = [m for e in entries['primary'] for m in e['members']]
n_new = sum(m['course'] == 'new' for m in all_members)
n_old = len(all_members) - n_new
papers_new = len({m['paper'] for m in all_members if m['course'] == 'new'})
pq_intro = (f'{n_new} questions from {papers_new} new-course papers ({getattr(cfg, 'NEW_SPAN', '2079–2082 + Model Set')}) and {n_old} on-syllabus '
            f'questions from old-course papers. Repeated questions appear once; each ★ means it was asked one more time. '
            f'Dashed year chips are old-course papers.')

page = (ROOT / 'artifact_template.html').read_text(encoding='utf-8')
page = page.replace('{{TITLE}}', html.escape(title))
page = page.replace('{{BODY}}', re.sub(r'<!--\s*title:.*?-->\n?', '', body, count=1))
page = page.replace('{{PQ_INTRO}}', pq_intro)
page = page.replace('{{PAST_QUESTIONS}}', '\n'.join(blocks))
page = page.replace('{{FOOTER}}', f'{cfg.SUBJECT} · Unit {unit}: {cfg.UNIT_NAMES[int(unit)]} · BSc CSIT 8th semester (TU). '
                                  f"Written in plain language from {getattr(cfg, 'NOTES_SRC', 'the class notes and the TU syllabus')}.")
page = page.replace('{{N_NEW}}', str(n_new)).replace('{{N_OLD}}', str(n_old))

out = subject / 'artifacts' / f'{cfg.SHORT}-Unit-{unit}.html'
out.write_text(page, encoding='utf-8')
print(f'wrote {out} ({len(page) // 1024} KB), {len(entries["primary"])} primary + {len(entries["cross"])} cross entries')
