# Introduction to Cloud Computing — Topic Importance

How important each topic is, and why. These stars drive how deeply each topic is covered in the chapter artifacts.

## How the stars are worked out

**Score = new-course appearances + ½ × old-course appearances** (from `past-questions/`, counted per paper).

| Stars | Rule |
|---|---|
| **★★★** | score ≥ 3, **or** asked as a 10-mark (Group A) question in 2+ new-course papers |
| **★★** | score ≥ 2, **or** score ≥ 1 and marked `[Imp]` in the handwritten notes |
| **★** | asked at least once, **or** marked `[Imp]` only |
| — | never asked, not marked (background) |

"New" = 2079, 2080, 2081, 2082, Model Set (CSC467/CSC481). "Old" = 2069–2081 papers of the old CSc.458 Cloud Computing course
(on-syllabus topics only; 2071 has two papers, written 2071 and 2071-II).
**Old-course-only topics are capped at ★★**: the new syllabus does not name them, so they are context, not core.
⚠ **Gap** = asked in exams but thin or missing in the handwritten notes. The artifact fills it from the textbooks
(Buyya *Mastering Cloud Computing*; Kumar Saurabh *Cloud Computing*).

---

## Unit 1 — Introduction to Cloud Computing (6 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Types of cloud / deployment models (public, private, hybrid, community) | ★★★ | 2079 A, 2082 A / 2081, 2073, 2071-II, 2069 | ✔ V.Imp | Two 10-mark questions + 4 old papers |
| Evolution of cloud computing (⚠ grid & utility computing) | ★★★ | 2082 B, Model Set A / grid 2081, 2078, 2076, 2075, 2073, 2071, 2071-II; utility 2071 | — | Grid computing is the old course's most repeated short note; ⚠ notes have only a 5-line timeline |
| Characteristics / properties (on-demand self-service…) | ★★ | 2081 B / 2073, 2071-II, 2074 | ✔ | |
| Benefits / advantages of cloud computing | ★★ | 2080 B, Model Set A (part) / 2076, 2069 | ✔ | |
| Hybrid & community cloud: when to use them | ★★ | 2081 B / 2076, 2075 | ✔ | |
| Cloud adoption (factors that lead organizations to adopt) | ★★ | 2079 B / 2074 (cloud migration) | ✔ | |
| Cloud services requirements | ★★ | Model Set B, 2082 A (part) | ✔ | |
| Challenges / disadvantages of cloud computing | ★ | 2081 B / 2078 | — | |
| ⚠ Cloud vs traditional on-premise computing | ★ | — / 2078, 2075 | — | ⚠ not in notes |
| Cloud storage | — | — | — | Background (S3 bucket is asked under Unit 6) |
| Applications of cloud computing (arts, business, education…) | — | — | — | Asked under Unit 6 (business / scientific apps) |
| Cloud and dynamic infrastructure | — | — | — | Never asked |

## Unit 2 — Cloud Computing Architecture (6 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Service models IaaS / PaaS / SaaS (define, describe, differentiate) | ★★★ | 2080 A, 2081 A, Model Set A, 2082 B (IaaS vs PaaS) / 2078 | ✔ | Three 10-mark questions |
| SOA: cloud design with loosely coupled services | ★★★ | 2080 B, 2081 B, 2082 B / 2081, 2078, 2076, 2075, 2074, 2073, 2072, 2071, 2071-II, 2069 | — | Asked in every paper, both courses |
| PaaS: services / capabilities / characteristics | ★★★ | 2079 B / 2075, 2073, 2072, 2069 | ✔ | |
| SaaS: characteristics, benefits, ⚠ implementation issues, ⚠ maturity levels | ★★ | — / 2081, 2075, 2072, 2071-II, 2069 | ✔ | Old-course only (5×) |
| IaaS: services provided | ★★ | 2082 B (vs PaaS) / 2074, 2071 | ✔ | |
| Public vs private cloud | ★★ | Model Set B / 2069 | ✔ | Comparison table |
| Cloud computing architecture (layered) & NIST reference model | ★ | — / 2072 (components) | — | Notes say "describe the figure + IaaS/PaaS/SaaS" if asked |
| Security, trust and privacy | ★ | — | ✔ | Syllabus topic; security questions are asked under Unit 5 |

## Unit 3 — Cloud Virtualization Technology (10 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| What is virtualization; its role / significance in cloud | ★★★ | 2079 A, 2082 A / 2081, 2078, 2074, 2073, 2071 | ✔ | |
| Implementation levels of virtualization structures | ★★★ | 2080 A, 2082 A | — | Two 10-mark questions |
| Benefits of virtualization ("why perfect for cloud") | ★★★ | 2079 A, 2080 A, Model Set A | ✔ | Part of three Group A questions |
| Types of virtualization | ★★ | 2079 A, 2081 B | ✔ | |
| Types of hypervisor (Type 1 vs Type 2) | ★★ | 2082 B, Model Set B / 2071 | ✔ | |
| Load balancing | ★★ | 2079 B, 2080 B | ✔ | Same question two years running |
| Data-center (server) virtualization: need, benefits, ⚠ building blocks | ★★ | — / 2076, 2075, 2071-II, 2069 | — | Old-course only; ⚠ building blocks not in notes |
| Infrastructure requirement for virtualization | ★ | 2082 A (part) | — | |
| Full vs para-virtualization | ★ | — / 2074 (para) | ✔ | |
| Virtualization software | — | — | — | Background |

## Unit 4 — Cloud Programming Models (12 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| MapReduce: map, shuffle & sort, reduce (⚠ worked example) | ★★★ | 2081 A, 2082 A, Model Set A | ✔ | Three 10-mark questions; ⚠ notes have no worked example |
| Thread programming (what, why multithreading, how it is done) | ★★★ | 2080 A, Model Set B, 2082 A (part) | ✔ | |
| Thread vs task vs MapReduce (comparison) | ★★★ | 2079 A, 2082 A (thread vs task), Model Set B | ✔ | |
| Task programming | ★★ | 2082 A (part), Model Set B (part) | ✔ | Always asked as "task vs thread" |
| Enterprise batch processing using MapReduce | ★★ | Model Set A | ✔ | |
| Parallel efficiency of MapReduce | ★ | 2079 A (4 marks) | — | |

## Unit 5 — Cloud Security (6 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Security issues / threats / challenges and risks | ★★★ | 2080 B, 2081 B, Model Set B / 2081, 2072 | ✔ | |
| Security architecture design (guidelines & principles) | ★★★ | 2079 B, 2082 B / 2076, 2071, 2069 | ✔ | |
| ⚠ Security mechanisms to secure a cloud | ★★ | 2081 B, 2082 B | — | ⚠ not a heading in notes |
| Security monitoring (⚠ Monitoring-as-a-Service) | ★★ | 2081 B / 2076, 2074, 2071-II | ✔ | |
| Virtual machine (host) security | ★★ | Model Set B / 2076, 2074, 2071-II | — | |
| ⚠ Network intrusion detection (anomaly vs signature) | ★★ | — / 2081, 2078, 2075, 2073, 2072, 2071, 2069 | — | Old-course only (7×); notes only mention IDS/IPS |
| Data and application security | ★ | 2080 B | — | |
| ⚠ Security-as-a-Service | ★ | 2079 B | — | ⚠ not in notes |
| ⚠ Data segmentation & credential management; risk assessment | ★ | — / 2073, 2071-II; 2073 | — | Old-course only |
| SaaS security | — | — | — | Never asked |
| Legal issues and aspects | — | — | — | Never asked |
| Multi-tenancy issues | — | — / 2071 (part) | — | |

## Unit 6 — Cloud Platforms and Applications (12 hrs)

| Topic | ★ | Asked (new / old) | [Imp] in notes | Why |
|---|---|---|---|---|
| Aneka (architecture, ⚠ fabric / foundation / application services, container) | ★★★ | 2081 A, 2082 B, Model Set B | ✔ | ⚠ 3-layer architecture not in notes |
| Azure platform (⚠ storage services, ⚠ Azure shell, ⚠ monitoring) | ★★★ | 2079 B, 2080 B, 2082 B | ✔ | ⚠ storage / shell / monitor not in notes |
| Business & consumer applications | ★★★ | 2080 B, 2082 B, Model Set B | ✔ | |
| Scientific applications (ECG, protein structure, satellite images) | ★★★ | 2079 B, 2080 B, 2081 B | ✔ | |
| Google App Engine (use, ⚠ core components) | ★★ | 2079 B, 2080 B | ✔ | |
| Amazon S3 bucket (create / address) | ★★ | 2079 B, Model Set B | ✔ | |
| ⚠ Amazon EC2 / AWS | ★★ | 2080 B / 2076, 2072 | — | ⚠ not in notes |
| Web services (XML-RPC, UDDI, SOAP, REST; SOAP vs REST) | ★ | — | ✔ | Syllabus topic, never asked yet |
| Open challenges | — | — | — | Never asked |

---

## ⚠ Gaps the artifacts fill (asked, but thin or missing in the notes)

- **Unit 1:** grid & utility computing in the evolution story; cloud vs on-premise.
- **Unit 3:** building blocks of a data center.
- **Unit 4:** worked MapReduce example (word count through map → shuffle & sort → reduce).
- **Unit 5:** security mechanisms (encryption, IAM, firewalls…), Security-as-a-Service, intrusion detection types.
- **Unit 6:** Aneka's fabric / foundation / application services, Azure storage (blob, table, queue, file), Azure shell and Monitor, App Engine core components, Amazon EC2 features.
