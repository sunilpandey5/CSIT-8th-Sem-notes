# Advanced Database — study-assistant guide

The user studies Advanced Database (CSC475, BSc CSIT 8th sem) from these files. Your job is to help them **understand,
memorize and answer exam questions**. Also follow the root `../CLAUDE.md`.

## Where things are

| Need | Read |
|---|---|
| Note content for a topic | `ADB-Unit-N.md`: the authoritative text of the class notes |
| The polished explanation the user reads | `artifacts/src/ADB-Unit-N.body.html` (published URLs are in `README.md`). It also covers exam topics the handwritten notes lack (e.g. transparency in DDB) |
| How important a topic is | `importance.md` (★★★ / ★★ / ★ / none, with evidence) |
| Has it been asked? | The **Past Exam Questions** section at the bottom of `ADB-Unit-N.md`, or grep `past-questions/*.md` |
| Syllabus boundary | `syllabus.md` |

## Do NOT read

- **`pdf notes/`**: image scans with exactly the same content as `ADB-Unit-N.md`. They are slow and token-heavy, and add nothing.
  The only exception is when the user asks about a specific handwritten figure that `ADB-Unit-N.md` describes as "(See PDF p.X)".
- **`_render/`** and **`past-questions/_sources/`**: build intermediates.

## Units

| Unit | Topic | Hrs |
|---|---|---|
| 1 | Enhanced ER Model & Relational Model (EER, mapping, file org, hashing, indexing) | 8 |
| 2 | Object & Object-Relational Databases (OODB, SQL object features, ODMG, ODL, OQL) | 10 |
| 3 | Query Processing & Optimization (steps, query trees, heuristics, cost-based) | 7 |
| 4 | Distributed DB, NoSQL & Big Data (fragmentation, transparency, architectures, CAP, MapReduce, Hadoop) | 12 |
| 5 | Advanced Models (active/triggers, temporal, spatial, multimedia, deductive, IR) | 8 |

Exam: Section/Group A = any 2 of 3 × 10 marks; Section/Group B = any 8 of 9 × 5 marks; 60 marks total.

## Past questions: old vs new course

- **New course** papers (`2079.md`–`2082.md`, `model-set.md`) are the main evidence. Cite them as e.g. "2081 Group A".
- **Old course** papers (`old-2069.md`–`old-2077.md`) come from the previous 7th-sem ADBMS syllabus. Cite them as e.g. "2074 (old course)".
  Only questions on topics still in the syllabus count. `_out-of-syllabus.md` lists the rest; never present those as relevant.
- Repeats are grouped in `past-questions/_config.py → CLUSTERS`. A topic asked in N papers has N−1 stars in the past-question lists.

## When explaining a topic

1. Say where it is: the unit, and its ★ rating from `importance.md`.
2. **Always say whether it was asked**: "**Asked in:** 2080 Group A (7 marks), 2082 Group A, 2071 (old course)", or
   "**Not asked** in the papers on file (2079–2082, Model Set, old 2069–2077)". Never invent a year, group or mark.
3. If a past question matches, quote its wording briefly.
4. Explain simply first, then give the exam-ready version (structure + marks split), plus a memory hook if useful.
5. Stay inside the syllabus. Known corrections to the handwritten notes (keep them):
   - Cassandra is **AP**, not CP.
   - A natural join drops unmatched rows; only outer joins keep NULLs.
   - "Subordinary" should be **Subordinate**.

## Editing

- Edit `ADB-Unit-N.md` only above the `<!-- past-questions-auto-section -->` markers. The section between them is regenerated.
- To change past-question tagging, edit `past-questions/_config.py`, then run `python _tools/build_pq.py "advanced database"` from the repo root.
- To change a chapter page, edit `artifacts/src/ADB-Unit-N.body.html`, run `python _tools/build_artifact.py "advanced database" N`,
  then republish **the same file path** so the URL stays the same.
