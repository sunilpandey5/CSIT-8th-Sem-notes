# BSc CSIT — 8th Semester Notes

Study notes for the three 8th-semester subjects. Each subject has:
- clean Markdown copies of the handwritten class notes;
- every past TU question, tagged by unit, with repeats marked;
- a star rating of topic importance;
- a readable **chapter-note page (Claude artifact) for every unit**.

Subjects are built one at a time, in the order Advanced Database → Cloud Computing → GIS.
Build plan: [artificats/plans/PLAN.md](artificats/plans/PLAN.md) · [plan artifact](https://claude.ai/artifact/XHvcSWNrpp2wdjq4KMD5KG)

---

## 1. Advanced Database (CSC475) ✅

**Hub:** https://claude.ai/artifact/66GhixVhMsnQJRGsgMZYdt · folder: [`advanced database/`](advanced%20database/README.md)

| Unit | Topic | Hours | ★★★ topics | Chapter notes | MD notes |
|---|---|---|---|---|---|
| 1 | Enhanced ER Model & Relational Model | 8 | EER features, spec vs gen, constraints, aggregation, EER → relational | [ADB Unit 1](https://claude.ai/artifact/TRxHy9wCT3Q4uGv1woRSDh) | [ADB-Unit-1.md](advanced%20database/ADB-Unit-1.md) |
| 2 | Object & Object-Relational Databases | 10 | OODB concepts, ODMG object model, SQL object extensions | [ADB Unit 2](https://claude.ai/artifact/9NJqL2GsMLUgLChASxQygD) | [ADB-Unit-2.md](advanced%20database/ADB-Unit-2.md) |
| 3 | Query Processing & Optimization | 7 | Processing steps, why optimize, heuristic optimization, strategies | [ADB Unit 3](https://claude.ai/artifact/NpiP8KBpkE1qbsubxvyKKX) | [ADB-Unit-3.md](advanced%20database/ADB-Unit-3.md) |
| 4 | Distributed DB, NoSQL & Big Data | 12 | DDB benefits, transparency, fragmentation, architectures, NoSQL, CAP | [ADB Unit 4](https://claude.ai/artifact/9WhZQLiLr6USp1uU9tMT5M) | [ADB-Unit-4.md](advanced%20database/ADB-Unit-4.md) |
| 5 | Advanced Database Models & Applications | 8 | Triggers, temporal, spatial, multimedia, deductive | [ADB Unit 5](https://claude.ai/artifact/4VWFSoEPWPS61HNbKvcQwo) | [ADB-Unit-5.md](advanced%20database/ADB-Unit-5.md) |

## 2. Introduction to Cloud Computing (CSC481) ⏳ not started

**Hub:** (pending) · folder: `cloud computing/`

| Unit | Topic | Hours | ★★★ topics | Chapter notes | MD notes |
|---|---|---|---|---|---|
| 1 | Introduction | 6 | (pending) | (pending) | (pending) |
| 2 | Cloud Computing Architecture | 6 | (pending) | (pending) | (pending) |
| 3 | Virtualization | 10 | (pending) | (pending) | (pending) |
| 4 | Programming Models | 12 | (pending) | (pending) | (pending) |
| 5 | Cloud Security | 6 | (pending) | (pending) | (pending) |
| 6 | Cloud Platforms & Applications | 12 | (pending) | (pending) | (pending) |

## 3. Geographical Information System (CSC482) ⏳ not started

**Hub:** (pending) · folder: `gis/` · there is no notes PDF, so the chapter notes will be written from the syllabus and past questions.

| Unit | Topic | Hours | ★★★ topics | Chapter notes |
|---|---|---|---|---|
| 1 | Introduction to GIS | 5 | (pending) | (pending) |
| 2 | Digital Mapping & Visualization | 5 | (pending) | (pending) |
| 3 | Spatial Data Structure & Database Design | 6 | (pending) | (pending) |
| 4 | Data Acquisition, Quality & Management | 9 | (pending) | (pending) |
| 5 | Spatial Analysis | 10 | (pending) | (pending) |
| 6 | Spatial Data Infrastructure | 3 | (pending) | (pending) |
| 7 | Open GIS | 7 | (pending) | (pending) |

---

## Repo layout

| Path | What |
|---|---|
| `<subject>/syllabus.md` | TU syllabus |
| `<subject>/<SHORT>-Unit-N.md` | Markdown clones of the handwritten notes, with past questions at the bottom |
| `<subject>/importance.md` | Topic star ratings and the evidence behind them |
| `<subject>/past-questions/` | One file per paper, every question unit-tagged |
| `<subject>/artifacts/` | Chapter-note pages (published as Claude artifacts) and their sources |
| `_tools/` | Shared scripts. [`HOW-IT-WAS-BUILT.md`](_tools/HOW-IT-WAS-BUILT.md) explains the pipeline |
| `artificats/` | Source URL list and the build plan |

Past-question sources: hamrocsit.com, samriddhicollege.edu.np, and ictbyte.com (GIS).
All artifacts are private by default; share them from each page's Share menu.
