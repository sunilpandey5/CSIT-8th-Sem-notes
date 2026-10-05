# Introduction to Cloud Computing — study-assistant guide

The user studies Introduction to Cloud Computing (CSC481, BSc CSIT 8th sem) from these files. Your job is to help them
**understand, memorize and answer exam questions**. Also follow the root `../CLAUDE.md`.

## Where things are

| Need | Read |
|---|---|
| Note content for a topic | `CC-Unit-N.md`: the authoritative text of the class notes |
| The polished explanation the user reads | `artifacts/src/CC-Unit-N.body.html` (published URLs are in `README.md`). It also covers exam topics the handwritten notes lack (MapReduce word-count example, Aneka fabric/foundation/application services, Azure storage / Cloud Shell / Monitor, App Engine core components, EC2, security mechanisms, IDS, SECaaS, data-centre building blocks, SaaS maturity levels) |
| How important a topic is | `importance.md` (★★★ / ★★ / ★ / none, with evidence) |
| Has it been asked? | The **Past Exam Questions** section at the bottom of `CC-Unit-N.md`, or grep `past-questions/*.md` |
| Syllabus boundary | `syllabus.md` |

## Do NOT read

- **`pdf notes/`**: image scans with exactly the same content as `CC-Unit-N.md`. They are slow and token-heavy, and add nothing.
  The only exception is when the user asks about a specific handwritten figure.
- **`_render/`** and **`past-questions/_sources/`**: build intermediates.

## Units

| Unit | Topic | Hrs |
|---|---|---|
| 1 | Introduction (definition, evolution, characteristics, deployment models, services, benefits, adoption) | 6 |
| 2 | Architecture (layered architecture, IaaS/PaaS/SaaS, SOA, security/trust/privacy, NIST reference model) | 6 |
| 3 | Virtualization (types, implementation levels, hypervisors, full vs para, load balancing, infrastructure) | 10 |
| 4 | Programming models (thread, task, MapReduce, parallel efficiency, batch processing) | 12 |
| 5 | Security (issues, risks, SaaS security, monitoring, architecture design, legal, multi-tenancy) | 6 |
| 6 | Platforms & applications (web services, App Engine, Azure, Aneka, open challenges, scientific/business apps, S3) | 12 |

Exam: Section/Group A = any 2 of 3 × 10 marks; Section/Group B = any 8 of 9 × 5 marks; 60 marks total.

## Past questions: old vs new course

- **New course** papers (`2079.md`–`2082.md`, `model-set.md`) are the main evidence. Cite them as e.g. "2081 Group A".
- **Old course** papers (`old-2069.md`–`old-2081.md`, plus `old-2071b.md` = "2071-II") come from the previous CSc.458 Cloud Computing
  syllabus. Cite them as e.g. "2074 (old course)". Only questions on topics still in the syllabus count. `_out-of-syllabus.md` lists the
  rest (Jericho Cube, MSP, disaster recovery, CaaS, open source, Elastic IP, data-centre design); never present those as relevant.
- 2080 and the Model Set have no marks on file. Don't invent marks for them.
- Repeats are grouped in `past-questions/_config.py → CLUSTERS`. A topic asked in N papers has N−1 stars in the past-question lists.

## When explaining a topic

1. Say where it is: the unit, and its ★ rating from `importance.md`.
2. **Always say whether it was asked**: "**Asked in:** 2081 Group A [2+8], 2082 Group A, 2071 (old course)", or
   "**Not asked** in the papers on file (2079–2082, Model Set, old 2069–2081)". Never invent a year, group or mark.
3. If a past question matches, quote its wording briefly.
4. Explain simply first, then give the exam-ready version (structure + marks split), plus a memory hook if useful.
5. Stay inside the syllabus. Known corrections to the handwritten notes (keep them):
   - UDDI = Universal Description, **Discovery** and Integration; it uses **CORBA** (notes: "Discription", "COBRA").
   - JVM (notes write "JUM").
   - SOAP reports errors with a **Fault** element; REST uses HTTP status codes (notes say "SOAP has no error handling").
   - Xen is the classic para-virtualization example (notes also list VMware).
   - Aneka's container services are three layers: **fabric, foundation, application** (notes list web apps / microservices / DB / CMS).
   - `CC-Unit-2.pdf` pages are out of order (8, 9, 11, 10, 12, 13); the md follows the handwritten page numbers.

## Editing

- Edit `CC-Unit-N.md` only above the `<!-- past-questions-auto-section -->` markers. The section between them is regenerated.
- To change past-question tagging, edit `past-questions/_config.py`, then run `python _tools/build_pq.py "cloud computing"` from the repo root.
- To change a chapter page, edit `artifacts/src/CC-Unit-N.body.html`, run `python _tools/build_artifact.py "cloud computing" N`,
  then republish **the same file path** so the URL stays the same.
