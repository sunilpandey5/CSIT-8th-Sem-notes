# Introduction to Cloud Computing (CSC481) — BSc CSIT 8th Semester

Handwritten class notes turned into clean Markdown, every past TU question tagged by unit, and a readable
**chapter-note artifact** for each unit (starred topics, diagrams, memory hooks, exam outlines, past questions).

**Hub page (start here):** https://claude.ai/artifact/Uj5ggXABXoyykS8ppJYvjT

## Chapters

| Unit | Unit name | Hours | ★★★ topics | Chapter notes (artifact) | MD notes |
|---|---|---|---|---|---|
| 1 | Introduction to Cloud Computing | 6 | Deployment models, evolution (+ grid, utility computing) | [Cloud Unit 1](https://claude.ai/artifact/Tusxp1x5SLWhYU4g1Bjdmn) | [CC-Unit-1.md](CC-Unit-1.md) |
| 2 | Cloud Computing Architecture | 6 | IaaS / PaaS / SaaS, SOA, PaaS services | [Cloud Unit 2](https://claude.ai/artifact/AiuohPrebBgxhHVErmCG98) | [CC-Unit-2.md](CC-Unit-2.md) |
| 3 | Cloud Virtualization Technology | 10 | Virtualization and its role in cloud, implementation levels, benefits | [Cloud Unit 3](https://claude.ai/artifact/HbuBEsEtH3KXabB6FEJHt9) | [CC-Unit-3.md](CC-Unit-3.md) |
| 4 | Cloud Programming Models | 12 | MapReduce (worked word count), thread programming, thread vs task vs MapReduce | [Cloud Unit 4](https://claude.ai/artifact/WM1ggWcnzziyMVtDRzrf3k) | [CC-Unit-4.md](CC-Unit-4.md) |
| 5 | Cloud Security | 6 | Security issues and risks, security architecture design | [Cloud Unit 5](https://claude.ai/artifact/49kXGzeZL8DinGxfsSZZoE) | [CC-Unit-5.md](CC-Unit-5.md) |
| 6 | Cloud Platforms and Applications | 12 | Aneka, Azure, scientific apps (ECG), business apps | [Cloud Unit 6](https://claude.ai/artifact/WQ2MEbh9z4FUVgxEoidBhj) | [CC-Unit-6.md](CC-Unit-6.md) |

The artifacts are private. Share them from each page's Share menu.

## Folder map

| Path | What it is |
|---|---|
| `syllabus.md` | TU syllabus (course code CSC481; exam papers print CSC467) |
| `CC-Unit-1..6.md` | Faithful Markdown clones of the handwritten PDF notes, each ending in an auto-generated **Past Exam Questions** section |
| `importance.md` | Star rating of every topic, with the evidence (which papers asked it), plus ⚠ gaps where the notes are thin |
| `artifacts/` | Chapter-note pages (`CC-Unit-N.html`, `CC-hub.html`) and their hand-written sources (`src/`) |
| `past-questions/` | One file per paper: `2079.md` … `2082.md`, `model-set.md` (new course), `old-2069.md` … `old-2081.md` (old course), `_out-of-syllabus.md` |
| `past-questions/_config.py` | Marks, old-paper transcriptions, unit classification (`CLASSIFY`) and repeat groups (`CLUSTERS`) |
| `pdf notes/` | Original scans. They have been fully transcribed, so there is no need to open them |

## Past questions

- **New course** (CSC467/CSC481, 8th sem): 2079, 2080, 2081, 2082, Model Set. Text comes from hamrocsit; marks were read from the
  Samriddhi College scans (2080 and the Model Set have no scan, so they have no marks).
- **Old course** (CSc.458 Cloud Computing): 2069, 2071, 2071-II, 2072–2076, 2078, 2081 from Samriddhi College. The 2071 file holds two
  different papers (`old-2071.md`, `old-2071b.md`). Only questions on topics still in the syllabus are used.
- Totals: 170 questions (60 new, 110 old); 31 of the old ones are out of syllabus (Jericho Cube, MSPs, disaster recovery / RPO / RTO,
  CaaS, open source, Elastic IP, cloud data centre design).
- Old-course topics kept because they fit a current syllabus topic: grid / utility computing (Unit 1), data-centre virtualization (Unit 3),
  intrusion detection, Monitoring-as-a-Service and host security (Unit 5). Topics asked only in old papers are capped at ★★.
- Repeated questions are listed once, with ★ per repeat.

Rebuild after editing `_config.py`: `python _tools/build_pq.py "cloud computing"` (see `../_tools/HOW-IT-WAS-BUILT.md`).
