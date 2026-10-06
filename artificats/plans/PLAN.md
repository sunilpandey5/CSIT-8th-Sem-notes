# 8th Semester Study Notes — Build Plan

> **Status:** Phase 0 + Phase 1 (Advanced Database) done 2026-10-04. Phase 2 (Cloud Computing) done 2026-10-05. Phase 3 (GIS) done 2026-10-06. All subjects built.
> **Subjects (in this order):** 1) Advanced Database → 2) Cloud Computing → 3) GIS
> **Created:** 2026-10-04 · **Repo:** `D:\Pictures2\CSIT\eighth sem` (git, branch `main`)

---

## 0. Ground rules for whoever implements this plan (Claude)

1. **One subject at a time. Never build all three in one pass.** Only start a subject when the user names it
   (e.g. "do ADB"). Expected first command: **Advanced Database only.**
2. Order is fixed: **Advanced Database → Cloud Computing → GIS.** Don't start the next subject without
   an explicit "go" from the user, even if the current one is finished.
3. Inside a subject, stop at the **Unit-1 artifact review gate** (§4, step S6). Show the user the Unit 1
   artifact, get feedback on style/depth, *then* do the remaining units.
4. Stay inside the TU syllabus (`syllabus.md`). Explaining in my own words is fine, adding off-syllabus topics is not.
5. Never invent past-question years, groups or marks. Cite only what is actually in `past-questions/`.
6. Commit at the end of each phase (one commit per subject phase), using the repo's attribution rule.

---

## 1. What already exists

### 1.1 Reference model: 7th sem Java (`..\seventh sem\JAVA\`)
How the Java notes were built (we reuse this and add more):

| Piece | What it is |
|---|---|
| `Java-Unit-1..8.md` | Faithful Markdown transcription ("clone") of the handwritten CamScanner PDFs. Keeps headings, `[Imp]` marks, tables, code, diagrams, side annotations. |
| `past-questions/{2077..2081,model-set,Model-Set-II}.md` | One file per paper, scraped from hamrocsit. Every question has a unit tag (`_Unit 5: ..._ (also touches Unit 7)`). |
| `past-questions/_build.py` + `_parsed.json` + `_unit_questions.json` | Pipeline: curl (browser UA, trailing slash) → regex out `const qnbankdata = {...}` → manual `CLASSIFY` dict → per-paper md + per-unit section. |
| `past-questions/HOW-IT-WAS-BUILT.md` | Gotchas: WebFetch 403s, needs `curl -A <UA> -L`, trailing slash on named slugs, don't strip `<tags>` after unescape, `python` not `python3`, keep temp JSON in project folder. |
| Auto-section in each unit md | `<!-- past-questions-auto-section -->` markers wrap "Past Exam Questions" (Primary / Cross-references). |
| `CLAUDE.md` | Tells Claude: read the md, never the PDFs; always say "Asked in: …" when explaining a topic. |
| `README.md` | Unit table + layout. `revision.md` = last-minute sheet with ★★★/★★/★ stars. |

### 1.2 8th sem inputs (verified 2026-10-04)

| Subject | Notes PDFs | Pages | Format |
|---|---|---|---|
| Advanced Database | `advanced database/pdf notes/ADBMS-Unit-1..5.pdf` | 18+9+8+12+6 = **53** | Handwritten scans, no text layer, has `[Imp]` margin marks |
| Cloud Computing | `cloud computing/pdf notes/CC-Unit-1..6.pdf` | 7+6+11+6+6+10 = **46** | Handwritten scans, no text layer, has `[Imp]` marks |
| GIS | **none** | — | Notes written from syllabus + standard textbooks + past questions |

Syllabus source: `D:\Pictures2\CSIT\csit-corrected167.pdf`. ADB = PDF p.128–129, Cloud = p.144–145, GIS = p.146–147 (has a text layer, so plain extraction works).

### 1.3 Past-question sources (verified working)

| Source | ADB | Cloud | GIS | How to fetch |
|---|---|---|---|---|
| **A. hamrocsit.com** | 2079, 2080, 2081, 2082, Model Set | 2079, 2080, 2081, 2082, Model Set | **empty** (`qnbankdata = []`) | Same as Java: `curl -sL -A "<Chrome UA>"` + trailing slash, parse `qnbankdata` JSON. |
| **B. samriddhicollege.edu.np** (new) | cat **272**: 2069–2077, 2079 (docx/pdf), "Old Course" 2081 (two files, check if one is really new), *New* 2080, *New* 2082 | cat **274**: 2069, 2071–2076, 2078, 2079, 2081 (×2), *New* 2082 | cat **275**: 2069, 2071, 2081, *New* 2082 | WP-File-Download AJAX: `admin-ajax.php?juwpfisadmin=false&action=wpfd&task=files.display&view=files&id=<cat>&rootcat=264` returns JSON with `linkdownload`. Then download the PDF/DOCX. |
| **C. ictbyte.com** (new) | — | (has a CC page too) | 2069, 2071–2076 | Plain HTML article; questions are text in the post body (`<h1>` … "Related Posts"). |

Source B formats: some PDFs have OCR text (e.g. ADB New 2082), some are image-only (e.g. ADB 2076). Image-only ones get rendered and transcribed visually. DOCX files are read with `python-docx`.

**Known issues to handle during implementation:**
- `past questions urls.txt` lists the *Cloud* Samriddhi anchor (`#264-274`) under GIS. The GIS category is **275**. Fix the file.
- **Old course vs new course.** Samriddhi marks papers "Old Course" / "New Course". The old syllabus differs from the current one (CSC475/481/482). Rules:
  - Always record course type in each paper's header: `Course: NEW` / `Course: OLD`.
  - Old-course questions are used only when the topic exists in the current `syllabus.md`. They are tagged `(old course)`.
  - Old-course questions on off-syllabus topics go in a `past-questions/_out-of-syllabus.md` list, not into the notes.
  - Check whether hamrocsit **2079** is old or new from the paper header.
- **Duplicates across sources.** The same paper (e.g. ADB 2082) appears on A and B. hamrocsit text is primary; B fills in missing years and serves as a cross-check. Keep only one copy of each paper, with both sources listed.
- The ictbyte Cloud page exists. Use it as a cross-check only if the user later adds it to the URL file.

---

## 2. Target folder layout

```
eighth sem/
├── CLAUDE.md                      ← reading-assistant guide (rename from existing empty claude.md)
├── README.md                      ← index of all subjects + ALL artifact URLs (per subject, per chapter)
├── .gitignore                     ← ignore pdf notes/, _sources/, _render/, tmp/
├── _tools/                        ← shared scripts (written once, in the first subject's phase)
│   ├── fetch_hamrocsit.py         ← source A → _sources/hamrocsit/*.html → _parsed.json
│   ├── fetch_samriddhi.py         ← source B → list category → download pdf/docx → text (OCR layer / docx / vision)
│   ├── fetch_ictbyte.py           ← source C → split article into papers
│   ├── render_pages.py            ← PDF page → PNG (for visual transcription)
│   ├── build_pq.py                ← generalized Java _build.py: per-subject config (unit names, CLASSIFY, papers)
│   └── HOW-IT-WAS-BUILT.md        ← Java doc + new gotchas (wpfd ajax, old/new course, dedupe)
├── artificats/
│   ├── past questions urls.txt
│   ├── plans/PLAN.md              ← this file (+ plan artifact URL)
│   └── tmp/                       ← scratch
├── advanced database/
│   ├── syllabus.md
│   ├── README.md · CLAUDE.md
│   ├── ADB-Unit-1..5.md           ← PDF clones (+ auto past-question section)
│   ├── importance.md              ← star rating per topic, with the evidence behind it
│   ├── artifacts/ADB-Unit-1..5.html  ← source files of the published artifact notes
│   ├── past-questions/{2079..2082, model-set, old-*.md}, _out-of-syllabus.md, _parsed.json, _config.py
│   │   └── _sources/ (raw html/pdf/docx, git-ignored)
│   └── pdf notes/ (originals, never edited, never read for Q&A)
├── cloud computing/   (same shape, CC-Unit-1..6)
└── gis/               (same shape, minus *.md clones and pdf notes; GIS-Unit-1..7 artifacts only)
```

---

## 3. What gets produced per subject (deliverables)

| # | Deliverable | ADB | Cloud | GIS |
|---|---|---|---|---|
| D1 | `syllabus.md` (from csit-corrected167.pdf) | ✔ | ✔ | ✔ |
| D2 | `<SUB>-Unit-N.md`: faithful clone of the handwritten PDF | ✔ (5) | ✔ (6) | ✘ no PDF |
| D3 | `past-questions/*.md` from **all** sources, unit-tagged, old/new marked | ✔ | ✔ | ✔ (B + C only) |
| D4 | Auto "Past Exam Questions" section at the bottom of each unit md | ✔ | ✔ | ✘ (lives in artifact) |
| D5 | `importance.md`: ★★★/★★/★ per topic + why | ✔ | ✔ | ✔ |
| D6 | **Artifact note per chapter** (my own readable version, shareable) | ✔ (5) | ✔ (6) | ✔ (7) |
| D7 | Subject hub artifact (links to every chapter artifact) | ✔ | ✔ | ✔ |
| D8 | Subject `README.md` (unit table + artifact URLs) and `CLAUDE.md` | ✔ | ✔ | ✔ |
| D9 | Root `README.md` and `CLAUDE.md` updated | ✔ | ✔ | ✔ |
| D10 | (Optional, on request) `revision.md` last-minute sheet like Java | ask | ask | ask |

---

## 4. Per-subject workflow (repeat for each subject, only when told)

### S1. Syllabus → `syllabus.md`
- Extract the subject's pages from `csit-corrected167.pdf` with PyMuPDF.
- Clean up: course title, code, full/pass marks, credit hrs, description, objectives, **units with hours**,
  lab works, textbooks. Fix mojibake (`�` → `'`/`–`).
- The hours per unit feed into the importance rating (§5).

### S2. PDF notes → `<SUB>-Unit-N.md` (ADB, Cloud only)
- Render each page to PNG (~150 dpi) in `_render/` (git-ignored), then transcribe page by page with vision.
- Same rules as Java: keep heading hierarchy, **keep `[Imp]` marks** (as `*[Imp]*`), tables → md tables,
  lists, examples, side notes. Diagrams → Mermaid/ASCII when simple, else a one-line description + `(see PDF p.X)`.
- Unclear handwriting → `[?]` with a best guess. Never silently invent text.
- Each unit file starts with `# UNIT-N: <name>` and the syllabus hours.

### S3. Past questions (all sources) → `past-questions/`
1. **Fetch A (hamrocsit)** for the 5 papers (trailing slash, browser UA). Parse `qnbankdata` + Group/Section split
   (same regex as Java).
2. **Fetch B (samriddhi)**: list the category via the wpfd AJAX, download every file to `_sources/samriddhi/`.
   Text: OCR layer → `python-docx` → visual transcription for image-only PDFs. Record course type (OLD/NEW) from the header or filename.
3. **Fetch C (ictbyte)**: GIS only. Split the article by "… Geographical Information System 20XX" headings.
4. **Merge & dedupe**: one md per paper (`2082.md`, `old-2076.md`, …). If a paper exists in several sources,
   list all of them under `Sources:` and use the cleanest text.
5. **Classify** each question to unit(s): manual `CLASSIFY` (primary first, then "also touches"),
   using a subject-specific keyword heuristic written into `_config.py`.
6. **Repeat detection**: group questions that ask the *same thing* (manually confirmed, not just keyword
   matched) into a `REPEATS` cluster id. This feeds the ★ repeat count used in the artifacts.
7. Run `build_pq.py` → per-paper md, `_unit_questions.json`, auto-section in each unit md.

### S4. Importance rating → `importance.md`
See §5. One table per unit: `Topic | ★ | asked (count, years) | [Imp] in notes? | why`.

### S5. Shared artifact template (first subject only, reused later)
- Load the `artifact-design` and `artifact-diagramming` skills, then build one HTML template (§6) used by every chapter.

### S6. Unit 1 artifact → ⛔ **REVIEW GATE**
- Build and publish `artifacts/<SUB>-Unit-1.html`, then send the user the link.
- **Stop.** Adjust depth, style and diagrams from the user's feedback before continuing.

### S7. Remaining unit artifacts
- One artifact per chapter, published separately, each with its own URL.
- Republish to the **same file path** so URLs stay stable.

### S8. Hub + READMEs + CLAUDE.md
- Subject hub artifact (chapter list with stars, hours, question counts, links).
- Subject `README.md` and root `README.md`: table of **every artifact URL per chapter**.
- Subject `CLAUDE.md` and root `CLAUDE.md` (§7).

### S9. Verify & commit
- Spot-check: every past question appears in exactly one paper file and in at least one unit.
  Repeat clusters are correct. Every artifact URL in README opens.
- Commit: `"<Subject>: notes, past questions, artifacts"`.

---

## 5. Importance stars — how topics are rated

| Stars | Meaning | Rule of thumb |
|---|---|---|
| **★★★** | Must know, asked repeatedly | asked ≥ 3 times (all sources), **or** a 10-mark Group A topic asked ≥ 2 times |
| **★★** | Important, likely to appear | asked 2 times, or asked once *and* marked `[Imp]` in the notes |
| **★** | Good to know, short-note material | asked once, or `[Imp]` only |
| *(none)* | Background / supporting | never asked, not marked |

Inputs (in priority order): repeat count across **new-course** papers > old-course repeats (on-syllabus topics only)
> `[Imp]` marks in the handwritten notes > unit hours in the syllabus.
For GIS (no notes), only past-question frequency and syllabus hours are used.

**The stars set the depth of each topic in the artifact:**

| ★ level | Depth in artifact |
|---|---|
| ★★★ | Full explanation in my own words + diagram + example + comparison table if relevant + **"How to write it in the exam"** answer skeleton + memory hook |
| ★★ | Clear explanation + diagram or table where it helps + memory hook |
| ★ | Short paragraph or bullets + one-line definition |
| none | 1–2 lines, or folded into a parent topic |

---

## 6. Artifact note design (per chapter)

**Goal:** my own readable version that is easier to understand and memorize than the PDF, can be shared with
classmates, and stays within the syllabus.

### Feedback from the ADB review gate (applies to all subjects)
- Unit 1 style and depth were approved as they were ("looks good").
- **The artifacts must be self-sufficient for the exam.** The user will not open the PDF notes. Every definition, list, table and worked example goes in the artifact. "See PDF page X" is allowed only for a figure that genuinely can't be redrawn.

### Page structure (every chapter)
1. **Header**: subject · Unit N · title · syllabus hours · total times asked · star legend.
2. **Topic map**: clickable list of all topics with their ★ rating (what to study first at a glance).
3. **Topic sections**, in syllabus order. Each one has:
   - title + ★ badge + "Asked: 3× (2079, 2081, 2082)" chip
   - explanation in plain language (depth set by stars)
   - **figure**: drawn inline SVG / Mermaid, or **"📄 See figure: ADBMS-Unit-1.pdf p.7"** when the
     handwritten diagram can't be redrawn faithfully
   - **Memory hook**: mnemonic / analogy / one-liner
   - **Exam skeleton** (★★★ only): the points to write, in order
4. **Comparison tables** for "differentiate between" topics (examiners love them).
5. **1-minute recap**: the whole chapter in ~10 bullets.
6. **Quick self-check**: 5–8 recall questions with click-to-reveal answers.
7. **Past questions (end of page)**:
   - every unique question **once**
   - repeated questions get a **★ per extra appearance** + the years, e.g. `★★ Explain CAP theorem. — 2080, 2081, 2082`
   - grouped by Group A (10 marks) / Group B (5 marks); old-course questions tagged `old`
   - questions that only touch this unit are listed under "Also related"

### Figures expected to be drawn (examples)
- **ADB:** EER specialization/generalization (disjoint/overlap, total/partial), union type, aggregation, EER→relational mapping,
  hashing/B+ tree index, ODMG object model, query tree + heuristic optimization steps, distributed DB architecture,
  fragmentation types, CAP triangle, NoSQL data-model comparison, MapReduce flow, Hadoop HDFS/YARN, ECA trigger flow.
- **Cloud:** evolution timeline, NIST characteristics, service-model stack (IaaS/PaaS/SaaS), deployment models,
  SOA-based cloud design, virtualization levels, Type-1 vs Type-2 hypervisor, load balancer, thread vs task vs MapReduce,
  cloud security architecture, Aneka architecture, Azure/AppEngine components.
- **GIS:** GIS components, raster vs vector, topology, map projection families (cylindrical/conic/azimuthal),
  data capture flow, GNSS trilateration, remote sensing process, buffer/overlay/network analysis, local/focal/zonal ops,
  interpolation (IDW), SDI components, web-GIS client-server architecture.

### GIS special rules (no PDF)
- Content comes from the syllabus sub-points (1.1 … 7.5), standard textbooks (Chang; ITC *Principles of GIS*) and the past questions.
- Banner on every GIS artifact: *"No class notes available. Prepared from the TU syllabus, standard GIS textbooks and past questions."*
- Use a figure-pointer to a textbook chapter only when a drawn figure would be wrong or too complex.
- Depth follows the same ★ rules, so heavily asked GIS topics (applications, raster vs vector, data capture,
  projection, GPS, metadata/clearing house, SDI, web GIS) get full treatment.

### Technical
- Shared design tokens, light/dark themes, mobile-friendly, inline SVG figures, no external images.
- `<title>` like `ADB Unit 4 — Distributed & NoSQL`. Description = one sentence.
- Artifacts are **private by default**. The user decides what to share.
- Publishing: first publish of each file creates a URL. Edits republish the same file path so the URL stays the same.
- Every URL is written into the subject README, the root README and the hub artifact right after publishing.

---

## 7. CLAUDE.md (reading assistant, not a build guide)

**Root `CLAUDE.md`**: short guide for helping the user *study*:
- subject map + where each subject's files live
- **never read `pdf notes/`** (scans; the md clones are the source of truth). Exception: specific figure pages listed per subject.
- when explaining a topic: use the unit md (ADB/Cloud) or artifact HTML (GIS), keep within syllabus,
  **always say "Asked in: …" or "not asked in papers on file"**, show the topic's ★ from `importance.md`
- answer style: simple words first, then the exam-ready version, include a memory hook
- never invent years / groups / marks
- point to the chapter artifact URL from README when useful

**Subject `CLAUDE.md`**: same pattern as Java's: folder map, skip-list, units table, past-question workflow,
old vs new course explanation, figure-page exceptions.

---

## 8. README files

- **Root `README.md`**: one table per subject → `Unit | Topic | Hours | ★ topics | Artifact link | MD notes`,
  + hub artifact link per subject + plan artifact link.
- **Subject `README.md`**: Java-style layout + the same artifact table.
- Link cells read **"(pending)"** until the artifact exists.

---

## 9. Subject reference: units

### Advanced Database (CSC475, 3 cr, 60+20+20) · notes: ADBMS-Unit-1..5.pdf
| Unit | Title | Hrs |
|---|---|---|
| 1 | Enhanced ER Model and Relational Model (EER, specialization/generalization, union, aggregation, ER/EER→relational, SQL advanced, file structures, hashing, indexing) | 8 |
| 2 | Object and Object-Relational Databases (ODB concepts, SQL extensions, ODMG/ODL, conceptual design, OQL, language binding) | 10 |
| 3 | Query Processing and Optimization (query trees, heuristics, execution plans, cost-based) | 7 |
| 4 | Distributed Databases, NoSQL, Big Data (fragmentation/replication/allocation, types, architectures, CAP, document/KV/column/graph, MapReduce, Hadoop) | 12 |
| 5 | Advanced Models & Applications (active/triggers, temporal, spatial, multimedia, deductive, IR & web search) | 8 |

### Introduction to Cloud Computing (CSC481, 3 cr, 60+20+20) · notes: CC-Unit-1..6.pdf
| Unit | Title | Hrs |
|---|---|---|
| 1 | Introduction (evolution, characteristics, types & services, benefits/challenges, applications, storage, requirements, dynamic infra, adoption) | 6 |
| 2 | Architecture (PaaS/SaaS/IaaS, public/private/community/hybrid, SOA design, security/trust/privacy) | 6 |
| 3 | Virtualization (types, implementation levels, benefits, server virt., software, hypervisor types, load balancing, infra reqs) | 10 |
| 4 | Programming Models (thread, task, MapReduce, parallel efficiency, enterprise batch, comparison) | 12 |
| 5 | Security (issues/risks, SaaS security, monitoring, architecture design, data/app, VM security, legal, multi-tenancy) | 6 |
| 6 | Platforms & Applications (web services, AppEngine, Azure, Aneka, open challenges, scientific/business/consumer apps) | 12 |

### Geographical Information System (CSC482, 3 cr, 60+20+20) · **no notes PDF**
| Unit | Title | Hrs |
|---|---|---|
| 1 | Introduction to GIS (concepts, components, history, functions, applications, DBMS, spatial vs attribute data) | 5 |
| 2 | Digital Mapping & Visualization (features/attributes, thematic maps, layers, scale, map elements/layout, projections & coordinate systems) | 5 |
| 3 | Spatial Data Structure & DB Design (objects vs fields, vector/raster, topology, formats/conversion, geodatabase) | 6 |
| 4 | Data Acquisition, Quality & Management (capture methods, georeferencing, digitization, quality, GNSS, RS, integration) | 9 |
| 5 | Spatial Analysis (geoprocessing, overlay, buffer, network; local/focal/zonal; interpolation, geostatistics, modeling; ModelBuilder, Python, PyQGIS) | 10 |
| 6 | Spatial Data Infrastructure (components, metadata, clearinghouse, architecture, interoperability, legal) | 3 |
| 7 | Open GIS (open concept, open-source software, web GIS, open data, case studies) | 7 |

---

## 10. Checklist / progress tracker

### Phase 0 — shared setup (done together with the first subject, ADB)
- [x] Rename `claude.md` → `CLAUDE.md`; add `.gitignore`
- [x] Fix GIS Samriddhi URL (cat 275) in `past questions urls.txt`
- [x] `_tools/` scripts + `HOW-IT-WAS-BUILT.md`
- [x] Artifact template (design tokens, components, SVG figure style)
- [x] Root README skeleton (all 3 subjects, links "(pending)")
- [x] Publish this plan as an artifact (done at planning time; URL in §11)

### Phase 1 — Advanced Database  ✅ done 2026-10-04
- [x] S1 syllabus.md  - [x] S2 ADB-Unit-1..5.md  - [x] S3 past questions (A + B)  - [x] S4 importance.md
- [x] S6 Unit-1 artifact → **review gate** (approved)  - [x] S7 Units 2–5 artifacts  - [x] S8 hub + READMEs + CLAUDE.md  - [x] S9 verify + commit

### Phase 2 — Cloud Computing  ✅ done 2026-10-05
- [x] S1  - [x] S2 CC-Unit-1..6.md  - [x] S3 (A + B)  - [x] S4  - [x] S6 gate (approved)  - [x] S7 Units 2–6  - [x] S8  - [x] S9

### Phase 3 — GIS  ✅ done 2026-10-06
- [x] S1  - [x] S3 (B + C)  - [x] S4  - [x] S6 gate (skipped: user asked for all units at once)  - [x] S7 Units 1–7  - [x] S8  - [x] S9

---

## 11. Artifact URL registry (filled in as we publish)

| Artifact | URL |
|---|---|
| This plan | https://claude.ai/artifact/XHvcSWNrpp2wdjq4KMD5KG (source: `artificats/plans/plan.html`) |
| Main hub (all subjects) | https://claude.ai/artifact/Qiy53fGkLC1GrUCSwht4Nw (source: `hub/main-hub.body.html`) |
| ADB hub | https://claude.ai/artifact/66GhixVhMsnQJRGsgMZYdt |
| ADB Unit 1 | https://claude.ai/artifact/TRxHy9wCT3Q4uGv1woRSDh |
| ADB Unit 2 | https://claude.ai/artifact/9NJqL2GsMLUgLChASxQygD |
| ADB Unit 3 | https://claude.ai/artifact/NpiP8KBpkE1qbsubxvyKKX |
| ADB Unit 4 | https://claude.ai/artifact/9WhZQLiLr6USp1uU9tMT5M |
| ADB Unit 5 | https://claude.ai/artifact/4VWFSoEPWPS61HNbKvcQwo |
| Cloud Unit 1 | https://claude.ai/artifact/Tusxp1x5SLWhYU4g1Bjdmn |
| Cloud hub | https://claude.ai/artifact/Uj5ggXABXoyykS8ppJYvjT |
| Cloud Unit 2 | https://claude.ai/artifact/AiuohPrebBgxhHVErmCG98 |
| Cloud Unit 3 | https://claude.ai/artifact/HbuBEsEtH3KXabB6FEJHt9 |
| Cloud Unit 4 | https://claude.ai/artifact/WM1ggWcnzziyMVtDRzrf3k |
| Cloud Unit 5 | https://claude.ai/artifact/49kXGzeZL8DinGxfsSZZoE |
| Cloud Unit 6 | https://claude.ai/artifact/WQ2MEbh9z4FUVgxEoidBhj |
| GIS hub | https://claude.ai/artifact/NmqWYY9YmcPZesNAppK9t3 |
| GIS Unit 1 | https://claude.ai/artifact/Ne2ePJqC9cPxyDF42bUvJj |
| GIS Unit 2 | https://claude.ai/artifact/EZQ95RF6Td9megnRSugz4V |
| GIS Unit 3 | https://claude.ai/artifact/3xVjMMym9WgGJJdY4E5XeV |
| GIS Unit 4 | https://claude.ai/artifact/C8irvWgJdUFhFnfnhjXmr4 |
| GIS Unit 5 | https://claude.ai/artifact/77WbHTLLRM2BETQyXH7M7U |
| GIS Unit 6 | https://claude.ai/artifact/4wfb7CeR6NqGEZQXYCeZtD |
| GIS Unit 7 | https://claude.ai/artifact/VNRn5Ne78M6YaVx5eusrDV |
