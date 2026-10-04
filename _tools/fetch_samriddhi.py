"""Download a subject's old-question files from samriddhicollege.edu.np and extract text.

Usage:
    python _tools/fetch_samriddhi.py "<subject folder>" <category id>
    ADB = 272, Cloud = 274, GIS = 275   (root category 264 = "B.Sc. CSIT Eighth Semester")

The page uses the WP File Download plugin, which loads the file list over AJAX:
    admin-ajax.php?juwpfisadmin=false&action=wpfd&task=files.display&view=files&id=<cat>&rootcat=264
The JSON response lists every file with its `linkdownload`.

Writes (git-ignored, under past-questions/_sources/samriddhi/):
    <file>.pdf / <file>.docx        raw download
    <file>.txt                      extracted text (PDF text layer or DOCX paragraphs)
    <file>-pNN.png                  page renders for PDFs with no usable text layer
    _index.json                     file list with title, ext, size, text length
"""
import json
import pathlib
import re
import sys
import urllib.request

import fitz  # PyMuPDF
import docx  # python-docx

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
BASE = ('https://samriddhicollege.edu.np/wp-admin/admin-ajax.php'
        '?juwpfisadmin=false&action=wpfd&task=files.display&view=files&id={cat}&rootcat=264')

subject = pathlib.Path(sys.argv[1])
cat = sys.argv[2]
out_dir = subject / 'past-questions' / '_sources' / 'samriddhi'
out_dir.mkdir(parents=True, exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


listing = json.loads(get(BASE.format(cat=cat)))
index = []
for f in listing.get('files', []):
    url = f['linkdownload']
    name = url.rstrip('/').split('/')[-1]
    stem = re.sub(r'\.[a-z0-9]+$', '', name)
    path = out_dir / name
    if not path.exists():
        path.write_bytes(get(url))
    text = ''
    renders = []
    if name.endswith('.pdf'):
        doc = fitz.open(path)
        text = '\n'.join(p.get_text() for p in doc)
        # A scan with an OCR layer still gets rendered: OCR is often noisy and needs checking.
        for i, page in enumerate(doc, 1):
            png = out_dir / f'{stem}-p{i:02d}.png'
            page.get_pixmap(dpi=110).save(png)
            renders.append(png.name)
    elif name.endswith('.docx'):
        d = docx.Document(path)
        lines = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                lines.append(' | '.join(c.text for c in row.cells))
        text = '\n'.join(lines)
    (out_dir / f'{stem}.txt').write_text(text, encoding='utf-8')
    index.append({'title': f.get('post_title') or f.get('title'), 'file': name,
                  'ext': f.get('ext'), 'text_chars': len(text.strip()), 'renders': renders})
    print(f"{index[-1]['title']:<45} {name:<55} text={len(text.strip()):>5} pages={len(renders)}")

(out_dir / '_index.json').write_text(json.dumps(index, indent=1), encoding='utf-8')
