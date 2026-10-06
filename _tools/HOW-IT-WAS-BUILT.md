# How the 8th-semester notes were built

This is the playbook for rebuilding or extending the notes: the past questions, the md clones and the chapter artifacts.
It explains **why** each step is shaped the way it is, so the gotchas don't have to be found again.
It extends the 7th-sem Java playbook (`..\seventh sem\JAVA\past-questions\HOW-IT-WAS-BUILT.md`); every Java gotcha still applies.

---

## TL;DR: the pipeline (per subject)

```
pdf notes/*.pdf ──render_pages.py──▶ _render/<stem>/pNN.png ──(read visually)──▶ <SHORT>-Unit-N.md   (md clone)

hamrocsit  ──fetch_hamrocsit.py──▶ past-questions/_hamrocsit.json          (new-course papers: text + groups)
samriddhi  ──fetch_samriddhi.py──▶ past-questions/_sources/samriddhi/*      (scans/docx: marks + old-course papers)
                                    └─ hand-transcribed into _config.py (NEW_PAPERS marks, OLD_PAPERS, CLASSIFY, CLUSTERS)

_config.py + _hamrocsit.json ──build_pq.py──▶ <paper>.md, old-<year>.md, _out-of-syllabus.md,
                                              _questions.json, unit-md auto-sections

artifacts/src/<SHORT>-Unit-N.body.html (hand-written) + _questions.json
        ──build_artifact.py──▶ artifacts/<SHORT>-Unit-N.html ──Artifact tool (publish)──▶ claude.ai URL
artifacts/src/<SHORT>-hub.body.html ──build_artifact.py <subject> hub──▶ artifacts/<SHORT>-hub.html
```

All commands run from the repo root, with `python` (Anaconda); there is no `python3`.
Set `PYTHONIOENCODING=utf-8` on Windows, or printing ★ / σ / ⋈ crashes with `UnicodeEncodeError`.

```bash
python _tools/render_pages.py "advanced database" 110
python _tools/fetch_hamrocsit.py "advanced database" advanced-database 2079 2080 2081 2082 model-set
python _tools/fetch_samriddhi.py "advanced database" 272
PYTHONIOENCODING=utf-8 python _tools/build_pq.py "advanced database"
PYTHONIOENCODING=utf-8 python _tools/build_artifact.py "advanced database" 1      # … 5, and: hub
```

---

## 1. Sources

| Source | What it gives | How it is fetched |
|---|---|---|
| **A · hamrocsit.com** | New-course papers as clean text, with groups | `qnbankdata` JSON inside the page (see the Java doc) |
| **B · samriddhicollege.edu.np** | Scanned / docx papers: **marks**, and the **old-course** papers 2069–2077 | WP File Download plugin, via AJAX |
| **C · ictbyte.com** | GIS only: one article containing 2069 and 2071–2076 | plain HTML article (GIS phase) |

Samriddhi category ids: **ADB = 272**, **Cloud = 274**, **GIS = 275** (root category 264).
The GIS anchor in `artificats/past questions urls.txt` was wrong and has been fixed to `#264-275-…`.
The **hamrocsit GIS question bank is empty** (`qnbankdata = []`), so GIS relies on B + C.

---

## 2. New gotchas (on top of the Java ones)

### G1: Samriddhi file lists are not in the page HTML
The download page renders its file list with JavaScript (the WP File Download plugin).
Get the list from the plugin's AJAX endpoint instead:

```
https://samriddhicollege.edu.np/wp-admin/admin-ajax.php?juwpfisadmin=false&action=wpfd
   &task=files.display&view=files&id=<category>&rootcat=264
```

It returns JSON with each file's title, extension and `linkdownload`. `fetch_samriddhi.py` then:
- downloads every file;
- extracts text from the PDF text layer or from the docx paragraphs and tables;
- renders each PDF page to `-pNN.png` at 110 dpi, because the scans' OCR layer is often garbage;
- writes `_index.json`.

### G2: hamrocsit "Section A " with a trailing space
The model-set page has `<strong>Section A </strong>`, with a space before the closing tag. The Java regex then put
only 9 of 12 questions into groups. The fixed split allows whitespace on both sides:

```python
re.split(r'<strong>\s*((?:Group|GROUP|Section|SECTION)\s+[A-Z])\s*</strong>', html_text)
```

`fetch_hamrocsit.py` also de-duplicates ids across groups, and falls back to a single group if no divider is found.

### G3: Old course vs new course
The 8th-sem subject (CSC461 on the papers, CSC475 in the syllabus) replaced the 7th-sem ADBMS course (CSc.401).

- **New course:** 2079, 2080, 2081, 2082 + Model Set. These are the main evidence.
- **Old course:** 2069–2077. A question is used **only if its topic is still in the syllabus**.
- Off-syllabus old questions get unit `[0]` in `CLASSIFY` and go to `_out-of-syllabus.md`. They don't count towards stars.
- **Importance score** = new-course count + ½ × old-course count, plus `[Imp]` marks from the handwritten notes. Full rules are in `importance.md`.

### G4: Mislabelled files on Samriddhi
Always open a file before trusting its name. In ADB:

| Samriddhi title | Actually is |
|---|---|
| `Advanced Database_Old Couse_2081` | a **DWDM** paper, so it was discarded |
| `ADBMS 2075 ii` | an **Advanced Java** paper, so it was discarded |
| `Old Course_2081` | the **new** 2081 paper (same as hamrocsit), used for marks |
| `2079` docx | has an old-style header but matches the new-course 2079 paper |

Every discarded file is listed in `_config.py → DISCARDED` and shown at the end of `_out-of-syllabus.md`.

### G5: Marks come from the scans, text from hamrocsit
hamrocsit has no marks. Marks per question (e.g. `3+7`, `2×2.5`) were read from the Samriddhi scans, in the same order
as the hamrocsit questions, and stored in `NEW_PAPERS[paper]['marks']`. The 2080 OCR layer was garbled, so its marks were
read from the rendered page image. The Model Set has no marks.

### G6: Repeats = clusters, not string matching
The same question is worded differently every year. Repeats are therefore declared by hand in `CLUSTERS`
(`name: (canonical text, [qids])`).
- An entry asked in **N papers** shows **N−1 stars**; runs longer than 4 are written `★×n`.
- The exact wording from every paper stays available under "Exact wording".
- A qid may appear in at most one cluster; `build_pq.py` refuses to build otherwise.

### G7: Cross-references show only the relevant members
When a cluster's primary unit is X but one member also touches unit Y, unit Y's list shows **only that member**,
not the whole cluster.

### G8: PDF transcription
Each PDF page is rendered and read visually (the handwriting has no text layer).
- Keep `[Imp]` marks; translate the Nepali side notes.
- Add *transcriber notes* where the original is wrong. In ADB: a natural-join table showing a NULL row, Cassandra listed as CP,
  a `stu_id = sub_id` join, "Subordinary"; and Unit-2 PDF pages 5 and 6 are the same scan.
- In Cloud: "Discription"/"COBRA" in UDDI (Discovery, CORBA), "JUM" (JVM), and `CC-Unit-2.pdf` pages in the order 8, 9, 11, 10, 12, 13.

### G9: Per-subject settings (added for Cloud)
- `_config.py` may set `OLD_CODE`, `OLD_DESC`, `OLD_SPAN` and `NEW_CODE`. `build_pq.py` and `build_artifact.py` use them in the
  old-paper headers and the "old course" labels. They default to the ADB wording, so ADB's output is unchanged.
- **The same hamrocsit qid in two papers** (Cloud's load-balancing question 36947 is listed under both 2079 and 2080): the second
  occurrence becomes `36947@2080`. Use that id in `CLASSIFY` and `CLUSTERS`.
- **Two papers in one Samriddhi file** (Cloud's 2071): give the second its own key (`2071b`) with `title: '2071-II'`.
- **Old-course-only topics are capped at ★★** in Cloud's `importance.md`, because the new syllabus does not name them.
- To check SVG figures without screenshotting the whole page, extract every `<figure>` into one page with the template's
  `<style>` and screenshot that (a scratch script did this for Cloud).

### G10: GIS (no notes, no hamrocsit bank)
- **No hamrocsit questions exist for GIS.** `_config.py` sets `NEW_TEXT` (same shape as `_hamrocsit.json`), built from text lists
  typed from the Samriddhi scans of 2081 and 2082. `build_pq.py` uses `NEW_TEXT` when present, else reads `_hamrocsit.json`.
  Question ids are `n<paper>-<num>`; old ones `o<year>-<num>`, the old model question `omodel-<num>`, short notes `8a..d`.
- `NEW_SPAN` (default `2079–2082 + Model Set`) sets the "new papers" wording; `NOTES_SRC` sets the footer's source line
  (default "the class notes and the TU syllabus"). ADB and Cloud output is unchanged.
- **ictbyte.com** has some old GIS papers as text. Fetch the page with curl and a browser User-Agent, save to
  `past-questions/_sources/ictbyte/`, and split the article by its "… Geographical Information System 20XX" headings.
  Each old paper's `'file'` holds its full source line, and `SAMRIDDHI='{file}'` prints it as-is.
- `UNIT_FILE` points at `GIS-Unit-{n}.md`, which does not exist, so the "append past questions to the unit md" step is skipped.
- Every GIS page carries a `p.banner` saying there are no class notes. Old-only topics are **not** star-capped (old syllabus ≈ new).

---

## 3. Chapter artifacts

- **Template:** `_tools/artifact_template.html` has the design tokens (light and dark), the fonts and the component CSS.
  Its placeholders are `{{TITLE}} {{BODY}} {{PQ_INTRO}} {{PAST_QUESTIONS}} {{FOOTER}}`.
- **Body:** `<subject>/artifacts/src/<SHORT>-Unit-N.body.html` is hand-written. Its first line is `<!-- title: … -->`.
  - **Building blocks:** `section.topic`, `.t3` (★★★ topics), `.asked`, `.def`, `.hook`, `.exam`, `.tbl`, `figure > svg`, `.recap`, `.quiz`.
  - **Diagrams:** inline SVG using the classes `box boxs hl ln dash acc accf tacc muted`, so they theme in light and dark.
    Arrow markers that are used at a line's *start* need `orient="auto-start-reverse"`.
  - **Generated diagrams:** the query trees in ADB Unit 3 were generated by a small script (node list + edges → SVG)
    and pasted into the body file.
- **Past questions:** `build_artifact.py` appends them, split into **Long** (asked in Group A), **Short** (Group B),
  **Old-course only** and **Also related** (cross-refs). Each one has year chips with marks.
- **Rule from the user: notes must be self-sufficient.** All text content (definitions, lists, tables, worked
  examples) goes in the artifact. "See PDF page X" is only for a figure that genuinely can't be redrawn.
- **Check before publishing:**
  - Run a tag-balance check (html.parser stack), look for leftover `{{…}}` and duplicate ids.
  - Screenshot the page with headless Edge to catch overlapping SVG labels:
    `msedge --headless=new --window-size=900,14000 --screenshot=out.png file:///…`
- **Publishing:** the first publish creates the URL; republishing the **same file path** keeps it.
  Each URL goes into the subject README, the root README, the hub body and PLAN.md §11.
  Hub links use `target="_blank"` because artifacts render in a frame.

---

## 4. Adding a new paper later (e.g. 2083)

1. `python _tools/fetch_hamrocsit.py "<subject>" <slug> 2083` (it merges into `_hamrocsit.json`) and/or `fetch_samriddhi.py`.
2. In `_config.py`: add `'2083'` to `NEW_PAPERS` with its title and marks, and add every new qid to `CLASSIFY`.
   Add repeats to existing `CLUSTERS` or create new ones.
3. `python _tools/build_pq.py "<subject>"`. Fix anything it reports (unclassified, unknown, or in two clusters).
4. Update `importance.md` if any stars change.
5. Rebuild and republish the affected unit artifacts (same file paths, so the URLs don't change).

---

## 5. What is committed / ignored

- **Committed:** md notes, `syllabus.md`, `importance.md`, `past-questions/*.md`, `_config.py`, `_hamrocsit.json`,
  `_questions.json`, the artifact sources and built HTML, and `_tools/`.
- **Ignored** (`.gitignore`): `**/past-questions/_sources/` (re-downloadable), `**/_render/` (re-renderable),
  `artificats/tmp/`, `__pycache__/`.
