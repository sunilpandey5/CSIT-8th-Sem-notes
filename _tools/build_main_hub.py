"""Build the all-subjects index page: hub/main-hub.body.html + the shared template -> hub/main-hub.html.

Usage:
    python _tools/build_main_hub.py
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
body = (ROOT.parent / 'hub' / 'main-hub.body.html').read_text(encoding='utf-8')
title = re.search(r'<!--\s*title:\s*(.*?)\s*-->', body).group(1)
page = (ROOT / 'artifact_template.html').read_text(encoding='utf-8')
page = re.sub(r'<section class="topic pq" id="past-questions">.*?</section>\n?', '', page, count=1, flags=re.S)
page = page.replace('{{TITLE}}', html.escape(title))
page = page.replace('{{BODY}}', re.sub(r'<!--\s*title:.*?-->\n?', '', body, count=1))
page = page.replace('{{FOOTER}}', 'BSc CSIT 8th semester (TU) · Advanced Database, Cloud Computing, GIS · notes index.')
out = ROOT.parent / 'hub' / 'main-hub.html'
out.write_text(page, encoding='utf-8')
print(f'wrote {out} ({len(page) // 1024} KB)')
