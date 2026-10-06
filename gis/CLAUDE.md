# Geographical Information System — study-assistant guide

The user studies Geographical Information System (CSC482, BSc CSIT 8th sem) from these files. Your job is to help them
**understand, memorize and answer exam questions**. Also follow the root `../CLAUDE.md`.

## Where things are

| Need | Read |
|---|---|
| Note content for a topic | `artifacts/src/GIS-Unit-N.body.html`. There are **no class notes and no `GIS-Unit-N.md` files**; these sources are the notes (published URLs are in `README.md`) |
| How important a topic is | `importance.md` (★★★ / ★★ / ★ / none, with evidence) |
| Has it been asked? | grep `past-questions/*.md` (each question is tagged with its unit), or the past-question list at the end of each built `artifacts/GIS-Unit-N.html` |
| Syllabus boundary | `syllabus.md` |

## Do NOT read

- **`past-questions/_sources/`**: downloaded scans and pages (build intermediates).
- The built `artifacts/GIS-Unit-N.html` files are large (template CSS); prefer the `src/*.body.html` sources.

## Units

| Unit | Topic | Hrs |
|---|---|---|
| 1 | Introduction (definition, components, history, functions, applications, GIS vs DBMS, spatial vs attribute data) | 5 |
| 2 | Digital mapping (map features, thematic maps, layers, scale, map elements, coordinate systems, datum, projection, UTM) | 5 |
| 3 | Data structures (phenomena, objects vs fields, vector, raster, quadtree, topology, DTM, formats, geodatabase) | 6 |
| 4 | Data acquisition (capture, georeferencing, data preparation, quality, GNSS / GPS, remote sensing, integration) | 9 |
| 5 | Spatial analysis (geoprocessing, overlay, buffer, network, local / focal / zonal, interpolation, modelling, Python) | 10 |
| 6 | SDI (concept, components, critical factors, metadata, clearinghouse, architecture, legal aspects) | 3 |
| 7 | Open GIS (open concept, OGC, open-source software and data, web GIS, case studies) | 7 |

Exam: Section A = any 2 of 3 × 10 marks; Section B = any 8 of 9 × 5 marks; 60 marks total.

## Past questions: old vs new course

- **New course** papers (`2081.md`, `2082.md`) are the main evidence. Cite them as e.g. "2081 Section A [2+2+6]". Only two exist.
- **Old course** papers (`old-2069.md`–`old-2076.md`, `old-model.md`) come from the previous CSc.459 GIS syllabus, which is very
  close to the current one. Cite them as e.g. "2074 (old course)". The old model question is "Model Q. (old)". Old papers have
  no per-question marks (each was 10 marks, "attempt any six"), except where the paper printed a split.
- `_out-of-syllabus.md` holds the one off-syllabus question (system analysis and design, 2069); never present it as relevant.
- Repeats are grouped in `past-questions/_config.py → CLUSTERS`. A topic asked in N papers has N−1 stars in the past-question lists.

## When explaining a topic

1. Say where it is: the unit, and its ★ rating from `importance.md`.
2. **Always say whether it was asked**: "**Asked in:** 2082 Section A [10], 2071 (old course)", or
   "**Not asked** in the papers on file (2081–2082, old 2069–2076 + model)". Never invent a year, section or mark.
3. If a past question matches, quote its wording briefly.
4. Explain simply first, then give the exam-ready version (structure + marks split), plus a memory hook if useful.
5. Stay inside the syllabus. Since there are no class notes, say "standard textbook treatment" rather than "your notes say".

## Editing

- To change past-question tagging, edit `past-questions/_config.py`, then run `python _tools/build_pq.py gis` from the repo root.
  The new papers' text lives in `NEW_TEXT` inside `_config.py` (there is no `_hamrocsit.json` for GIS).
- To change a chapter page, edit `artifacts/src/GIS-Unit-N.body.html`, run `python _tools/build_artifact.py gis N`,
  then republish **the same file path** so the URL stays the same.
- Every GIS page keeps the banner saying there are no class notes.
