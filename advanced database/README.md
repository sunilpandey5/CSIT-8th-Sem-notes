# Advanced Database (CSC475) — BSc CSIT 8th Semester

Handwritten class notes turned into clean Markdown, every past TU question tagged by unit, and a readable
**chapter-note artifact** for each unit (starred topics, diagrams, memory hooks, exam outlines, past questions).

**Hub page (start here):** https://claude.ai/artifact/66GhixVhMsnQJRGsgMZYdt

## Chapters

| Unit | Unit name | Hours | ★★★ topics | Chapter notes (artifact) | MD notes |
|---|---|---|---|---|---|
| 1 | Enhanced ER Model & Relational Model | 8 | EER features, spec vs gen, constraints, aggregation, EER → relational mapping | [ADB Unit 1](https://claude.ai/artifact/TRxHy9wCT3Q4uGv1woRSDh) | [ADB-Unit-1.md](ADB-Unit-1.md) |
| 2 | Object & Object-Relational Databases | 10 | OODB concepts, ODMG object model, object extensions to SQL | [ADB Unit 2](https://claude.ai/artifact/9NJqL2GsMLUgLChASxQygD) | [ADB-Unit-2.md](ADB-Unit-2.md) |
| 3 | Query Processing & Optimization | 7 | Query-processing steps, why optimize, heuristic optimization, strategies | [ADB Unit 3](https://claude.ai/artifact/NpiP8KBpkE1qbsubxvyKKX) | [ADB-Unit-3.md](ADB-Unit-3.md) |
| 4 | Distributed DB, NoSQL & Big Data | 12 | DDB benefits, transparency, fragmentation, architectures, NoSQL, CAP | [ADB Unit 4](https://claude.ai/artifact/9WhZQLiLr6USp1uU9tMT5M) | [ADB-Unit-4.md](ADB-Unit-4.md) |
| 5 | Advanced Database Models & Applications | 8 | Active DB & triggers, temporal, spatial, multimedia, deductive | [ADB Unit 5](https://claude.ai/artifact/4VWFSoEPWPS61HNbKvcQwo) | [ADB-Unit-5.md](ADB-Unit-5.md) |

The artifacts are private. Share them from each page's Share menu.

## Folder map

| Path | What it is |
|---|---|
| `syllabus.md` | TU syllabus (course code CSC475; exam papers print CSC461) |
| `ADB-Unit-1..5.md` | Faithful Markdown clones of the handwritten PDF notes, each ending in an auto-generated **Past Exam Questions** section |
| `importance.md` | Star rating of every topic, with the evidence (which papers asked it), plus ⚠ gaps where the notes are thin |
| `artifacts/` | Chapter-note pages (`ADB-Unit-N.html`, `ADB-hub.html`) and their hand-written sources (`src/`) |
| `past-questions/` | One file per paper: `2079.md` … `2082.md`, `model-set.md` (new course), `old-2069.md` … `old-2077.md` (old course), `_out-of-syllabus.md` |
| `past-questions/_config.py` | Marks, old-paper transcriptions, unit classification (`CLASSIFY`) and repeat groups (`CLUSTERS`) |
| `pdf notes/` | Original scans. They have been fully transcribed, so there is no need to open them |

## Past questions

- **New course** (CSC461, 8th sem): 2079, 2080, 2081, 2082, Model Set. Text comes from hamrocsit; marks were read from the Samriddhi College scans.
- **Old course** (CSc.401, 7th-sem ADBMS): 2069–2077 from Samriddhi College. Only questions on topics that are still in the syllabus are used.
- Totals: 176 questions (60 new, 116 old); 41 of the old ones are out of syllabus.
- Repeated questions are listed once, with ★ per repeat.
- Two mislabelled files on the source site were discarded (one is a DWDM paper, one an Advanced Java paper). See `_out-of-syllabus.md`.

Rebuild after editing `_config.py`: `python _tools/build_pq.py "advanced database"` (see `../_tools/HOW-IT-WAS-BUILT.md`).
