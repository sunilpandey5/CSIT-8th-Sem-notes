# Geographical Information System (CSC482) — BSc CSIT 8th Semester

There are **no class notes** for GIS. Instead, each unit has a readable **chapter-note artifact** written from the TU syllabus,
standard textbooks (Chang, *Introduction to Geographic Information Systems*; ITC, *Principles of GIS*) and the past questions.
Each artifact has starred topics, drawn diagrams, worked examples, memory hooks, exam outlines and every past question for the unit.

**Hub page (start here):** https://claude.ai/artifact/NmqWYY9YmcPZesNAppK9t3

## Chapters

| Unit | Unit name | Hours | ★★★ topics | Chapter notes (artifact) |
|---|---|---|---|---|
| 1 | Introduction to GIS | 5 | Definition, concept, applications and benefits of GIS | [GIS Unit 1](https://claude.ai/artifact/Ne2ePJqC9cPxyDF42bUvJj) |
| 2 | Digital Mapping Concepts and Visualization | 5 | Map projection (types, UTM), map elements and layout | [GIS Unit 2](https://claude.ai/artifact/EZQ95RF6Td9megnRSugz4V) |
| 3 | Spatial Data Structure and Database Design | 6 | Geographic phenomena and data modelling, raster vs vector | [GIS Unit 3](https://claude.ai/artifact/3xVjMMym9WgGJJdY4E5XeV) |
| 4 | Data Acquisition, Data Quality and Management | 9 | GPS / GNSS, remote sensing, RS + GNSS integration | [GIS Unit 4](https://claude.ai/artifact/C8irvWgJdUFhFnfnhjXmr4) |
| 5 | Spatial Analysis | 10 | Overlay, raster local / focal / zonal operations, interpolation | [GIS Unit 5](https://claude.ai/artifact/77WbHTLLRM2BETQyXH7M7U) |
| 6 | Introduction to Spatial Data Infrastructure | 3 | Metadata, clearinghouse and data-sharing problems | [GIS Unit 6](https://claude.ai/artifact/4wfb7CeR6NqGEZQXYCeZtD) |
| 7 | Open GIS | 7 | Web-based GIS | [GIS Unit 7](https://claude.ai/artifact/VNRn5Ne78M6YaVx5eusrDV) |

The artifacts are private. Share them from each page's Share menu.

## Folder map

| Path | What it is |
|---|---|
| `syllabus.md` | TU syllabus (course code CSC482; exam papers print CSC468) |
| `importance.md` | Star rating of every topic, with the evidence (which papers asked it) |
| `artifacts/` | Chapter-note pages (`GIS-Unit-N.html`, `GIS-hub.html`) and their hand-written sources (`src/`). **The sources are the notes.** |
| `past-questions/` | One file per paper: `2081.md`, `2082.md` (new course), `old-2069.md` … `old-2076.md`, `old-model.md` (old course), `_out-of-syllabus.md` |
| `past-questions/_config.py` | Question text of the new papers (`NEW_TEXT`), marks, old-paper transcriptions, unit classification (`CLASSIFY`) and repeat groups (`CLUSTERS`) |

## Past questions

- **New course** (CSC468/CSC482, 8th sem): 2081 and 2082 are the only papers so far. Text and marks were read from the
  Samriddhi College scans (no hamrocsit bank exists for GIS).
- **Old course** (CSc.459 GIS): 2069, 2071–2076 and the old model question, from Samriddhi College and ictbyte.com.
- Totals: 108 questions and short-note items (24 new, 84 old). Only one is out of syllabus ("system analysis and design of GIS", 2069).
  The old syllabus is very close to the current one, so old-only topics are not star-capped.
- Repeated questions are listed once, with ★ per repeat.

Rebuild after editing `_config.py`: `python _tools/build_pq.py gis` (see `../_tools/HOW-IT-WAS-BUILT.md`).
