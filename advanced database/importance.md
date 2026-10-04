# Advanced Database — Topic Importance

How important each topic is, and why. These stars drive how deeply each topic is covered in the chapter artifacts.

## How the stars are worked out

**Score = new-course appearances + ½ × old-course appearances** (from `past-questions/`, counted per paper).

| Stars | Rule |
|---|---|
| **★★★** | score ≥ 3, **or** asked as a 10-mark (Group A) question in 2+ new-course papers |
| **★★** | score ≥ 2, **or** score ≥ 1 and marked `[Imp]` in the handwritten notes |
| **★** | asked at least once, **or** marked `[Imp]` only |
| — | never asked, not marked (background) |

"New" = 2079, 2080, 2081, 2082, Model Set. "Old" = 2069–2077 (old 7th-sem ADBMS course, on-syllabus topics only).
⚠ **Gap** = asked in exams but thin or missing in the handwritten notes. The artifact fills it from the textbook (Elmasri & Navathe).

---

## Unit 1 — Enhanced ER Model and Relational Model (8 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| EER → relational mapping (incl. ER mapping steps 1–9) | ★★★ | 2082 B, 2079 A / 2077, 2074, 2069 | ✔ | Asked 5×, includes a 10-mark design + convert question |
| Constraints on specialization/generalization (disjoint/overlap, total/partial) | ★★★ | 2081 B, 2082 B ×2, 2079 A / 2073 | ✔ | 2082 asked it twice in one paper |
| Features of EER model (subclass, spec/gen, union, aggregation) | ★★★ | 2080 A, Model Set A / 2076 | ✔ | Two 10-mark appearances |
| Specialization vs generalization | ★★★ | Model Set B, 2080 A (part) / 2072, 2069 | ✔ | Comparison table asked repeatedly |
| Aggregation | ★★★ | 2079 B, 2080 B, Model Set A (part) | — | 3 new-course papers |
| Superclass / subclass (supertype / subtype) | ★★ | 2082 B / 2076, 2072 | — | |
| Hashing (static vs dynamic) | ★★ | 2080 B, 2081 B | ✔ | |
| Indexing (types; ⚠ multilevel index) | ★★ | 2079 B, Model Set B (note) | ✔ | ⚠ "multilevel index" not in notes |
| File structures & file organization (⚠ "primary file organization") | ★★ | 2080 B (part) | ✔ | ⚠ term not used in notes |
| Union types / category | ★ | (inside EER features) | — | Part of EER features answer |
| Indexing vs hashing | ★ | — | ✔ | |
| SQL advanced features (UNION, INTERSECT, MINUS, LIMIT) | ★ | — | ✔ | |
| ER model revised, keys, relational model revised, joins | — | — | "lesser imp" | Background revision |

## Unit 2 — Object and Object Relational Databases (10 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Object database concepts / features / benefits (OID, encapsulation, inheritance…) | ★★★ | 2079 A, 2081 A, Model Set B / 2071 | ✔ | Two 10-mark questions |
| ODMG object model | ★★★ | 2079 B, 2080 B, 2081 B / 2076 | — | Asked in 3 consecutive years |
| Object database extensions to SQL (ORDB features of SQL) | ★★★ | 2080 A (part) / 2077, 2073, 2072 | ✔ | |
| Type constructors (⚠ how they build complex objects) | ★★ | 2081 A (part) / 2077, 2075 | — | ⚠ only one line in notes |
| OODB vs ORDB / OODBMS vs RDBMS | ★★ | 2080 A / 2069 | ✔ | 10-mark comparison |
| Object persistence: persistent vs transient, ⚠ naming & reachability | ★★ | 2082 B / 2071, 2069 | ✔ | ⚠ naming/reachability not in notes |
| ODL (⚠ graphical notation for ODL schemas) | ★★ | 2080 B (part), 2082 B | — | ⚠ notation diagram not in notes |
| OQL | ★★ | 2079 B (part), Model Set B | ✔ | |
| ⚠ Structured vs unstructured complex objects | ★★ | — / 2077, 2074, 2072, 2071, 2070 | — | Old-course favourite; not in notes |
| Objects vs literals | ★ | — / 2072, 2071, 2070 | — | Table in notes |
| Object-relational model | ★ | 2079 A (part) | — | |
| ⚠ Encapsulation & abstract data types; ⚠ single/multiple/selective inheritance | ★ | — / 2074, 2073; 2072, 2071 | — | Old course only |
| Object database conceptual design | ★ | — / 2070 | — | |
| Language binding (C++, Java, Smalltalk) | — | — | — | Never asked |

## Unit 3 — Query Processing and Optimization (7 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Heuristic query optimization (rules + optimized query tree example) | ★★★ | 2082 A, 2081 A, 2080 B / 2075 | — | Two 10-mark questions, back to back |
| Why query optimization is needed | ★★★ | 2079 B, 2081 A, Model Set A / 2077, 2072 | ✔ | Nearly every paper |
| Query optimization strategies (cost-based, heuristic, semantic) | ★★★ | 2082 B (cost-based), Model Set A | **V.Imp** | Marked V.Imp |
| Query processing: concept & steps; QP vs QO | ★★★ | 2080 B, 2079 B / 2076, 2075 | ✔ | |
| Heuristic vs cost-based (comparison table) | ★★ | Model Set A | ✔ | |
| Query trees and why we need them | ★★ | 2081 B, Model Set B | ✔ | |
| Choice of query execution plans | ★★ | 2079 B | ✔ | |
| Query cost measure (b·tT + S·tS) | ★ | — / 2076 | — | |
| ⚠ Reasons for converting SQL to relational algebra | ★ | 2082 A (2 marks) | — | ⚠ not in notes |

## Unit 4 — Distributed Databases, NoSQL Systems, and Big Data (12 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Distributed DB: concept, advantages (⚠ availability, reliability, scalability) | ★★★ | 2079 A, 2080 A / 2075, 2071, 2069 | ✔ | Two 10-mark questions |
| ⚠ Transparency in distributed DB (types) | ★★★ | 2080 A, 2082 A / 2071 | — | ⚠ **missing from notes**: two 10-mark asks |
| Distributed database architectures | ★★★ | 2081 A, 2082 A | — | Two 10-mark asks |
| Data fragmentation (horizontal / vertical / hybrid) | ★★★ | 2079 B, 2080 B, 2081 A, Model Set A / 2076 | ✔ | 4 new-course papers |
| NoSQL: why, ⚠ characteristics/features, RDBMS vs NoSQL | ★★★ | 2079 B, 2080 B, 2082 B | ✔ | ⚠ "characteristics" list thin in notes |
| CAP theorem | ★★★ | 2079 B, 2081 B, 2082 B | ✔ | |
| Replication & allocation | ★★ | 2082 B, Model Set B / 2074 | ✔ | |
| Big Data (3 V's) | ★★ | 2080 B, 2081 B | ✔ (short note) | |
| MapReduce | ★★ | 2081 B, Model Set B | ✔ (short note) | |
| Types of NoSQL (document, key-value, column, graph) | ★★ | Model Set B (document) | ✔ | |
| Types of distributed DB (homogeneous / heterogeneous) | ★ | — / 2075, 2070 | — | |
| Hadoop | ★ | — | ✔ (short note) | |

## Unit 5 — Advanced Database Models, Systems, and Applications (8 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Active database & triggers (ECA, example, uses) | ★★★ | 2079 B, 2080 B, 2081 B, 2082 A / 6 old | ✔ | **Most-asked topic in the subject** |
| Spatial database (vs regular DB, ⚠ types of spatial analysis) | ★★★ | 2079 B, 2081 B, 2082 A / 2075, 2074, 2069 | — | ⚠ analysis types not in notes |
| Temporal database (valid / transaction / bi-temporal) | ★★★ | Model Set B / 7 old | ✔ | Old-course favourite |
| Multimedia database | ★★★ | 2081 B, Model Set B / 2075, 2074, 2072, 2070 | ✔ | |
| Deductive database (facts, rules, Datalog) | ★★★ | 2079 B, 2082 A / 2076, 2071 | — | |
| Information retrieval & web search (IR vs data retrieval) | ★★ | 2080 B | ✔ | |
| Row-level vs statement-level triggers | ★ | (part of trigger answers) | — | |

---

## Highest-yield list (study these first)

1. **Active database & triggers** (asked in every new-course paper)
2. **Heuristic query optimization** with the optimized query tree example
3. **Distributed DB**: advantages, **transparency**, architecture, **fragmentation**
4. **EER**: features, constraints, spec vs gen, aggregation, **EER → relational mapping**
5. **Object DB concepts**, **ODMG object model**, ORDB features of SQL
6. **NoSQL + CAP theorem**
7. **Spatial, temporal, multimedia, deductive** databases (short-note material)
