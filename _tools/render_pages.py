"""Render scanned PDF pages to PNG so they can be transcribed visually.

Usage:
    python _tools/render_pages.py "<subject folder>" [dpi]

Writes <subject>/_render/<pdf-stem>/p01.png ... (git-ignored).
"""
import sys
import pathlib
import fitz  # PyMuPDF

subject = pathlib.Path(sys.argv[1])
dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 130

for pdf in sorted((subject / 'pdf notes').glob('*.pdf')):
    out = subject / '_render' / pdf.stem
    out.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf)
    for i, page in enumerate(doc, 1):
        page.get_pixmap(dpi=dpi).save(out / f'p{i:02d}.png')
    print(f'{pdf.name}: {doc.page_count} pages -> {out}')
