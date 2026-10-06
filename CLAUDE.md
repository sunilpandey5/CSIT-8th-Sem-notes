# 8th-semester notes — study-assistant guide

This repo holds the user's BSc CSIT 8th-semester study material. When the user asks about a topic, help them
**understand it, remember it and write it in the exam**. Each subject folder has its own `CLAUDE.md` with details:
read it when working in that subject.

## Subjects

| Subject | Folder | Status | Main sources |
|---|---|---|---|
| Advanced Database (CSC475) | `advanced database/` | ✅ notes + artifacts done | `ADB-Unit-N.md`, `importance.md`, `past-questions/` |
| Introduction to Cloud Computing (CSC481) | `cloud computing/` | ✅ notes + artifacts done | `CC-Unit-N.md`, `importance.md`, `past-questions/` |
| Geographical Information System (CSC482) | `gis/` | ✅ artifacts done (no class notes) | `artifacts/src/GIS-Unit-N.body.html`, `importance.md`, `past-questions/` |

Chapter-note artifact URLs for every unit are in `README.md` (root and per subject).

## Rules

- **Never read `pdf notes/`.** They are image scans; the `*-Unit-N.md` files contain the same content and are the source of truth.
  Open a PDF page only when the user asks about a specific handwritten figure that the md marks "(See PDF p.X)".
  Also skip `_render/` and `past-questions/_sources/`.
- **Always flag past-exam appearance** when explaining a topic:
  - "**Asked in:** 2080 Group A (7 marks), 2074 (old course)", from the unit md's Past Exam Questions section or `past-questions/*.md`;
  - or "**Not asked** in the papers on file". Say this honestly.
- **Never invent** years, groups, marks or questions. Cite only what is in `past-questions/`.
- **Show importance:** give the topic's ★ rating from the subject's `importance.md`.
- **Stay inside the syllabus** (`<subject>/syllabus.md`). Old-course questions marked out of syllabus (`_out-of-syllabus.md`) are not exam material.
- **Answer style:**
  1. A simple explanation first, in plain words with an example.
  2. Then the exam-ready version: definition, points or table, diagram if useful, and how the marks would split.
  3. A short memory hook, when it helps.
- Point the user to the chapter artifact (URL in the README) when a diagram or a fuller write-up would help.

## Building / extending (only when the user asks)

The build plan is `artificats/plans/PLAN.md`. Subjects are built **one at a time**, in the order ADB → Cloud → GIS, and only
when the user says so. Tools and gotchas are in `_tools/HOW-IT-WAS-BUILT.md`. Chapter artifacts must be self-sufficient:
all content goes in the page; "see PDF" is only for figures that can't be redrawn.
