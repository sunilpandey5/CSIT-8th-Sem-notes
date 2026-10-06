# Geographical Information System — Topic Importance

How important each topic is, and why. These stars set how deeply each topic is covered in the chapter artifacts.
GIS has **no class notes**, so the stars come only from past-question frequency and the syllabus hours.

## How the stars are worked out

**Score = new-course appearances + ½ × old-course appearances** (from `past-questions/`, counted per paper).

| Stars | Rule |
|---|---|
| **★★★** | score ≥ 3, **or** asked in **both** new-course papers |
| **★★** | score ≥ 1.5, **or** asked in one new-course paper |
| **★** | asked at least once |
| — | never asked (background) |

"New" = 2081, 2082 (CSC468 "NEW COURSE"; only two papers exist so far). "Old" = 2069, 2071–2076 and the old model question
(CSc.459). The old GIS syllabus is very close to the current one, so old-only topics are **not** capped (unlike Cloud).
Only one old question is out of syllabus ("system analysis and design of GIS", 2069).

---

## Unit 1 — Introduction to GIS (5 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| Definition, concept, applications and benefits of GIS (Nepal: mountains, agriculture, municipalities, transport) | ★★★ | — / 2069, 2071, 2072, 2073, 2075, 2076, Model Q. (×2) | The opening question of almost every old paper |
| Functions of GIS (input, storage, manipulation, analysis, output) | ★★ | 2082 B, 2081 A (part) / 2073 (functional components) | |
| Spatial vs attribute data, and joining them | ★★ | 2081 B / — | |
| Components of GIS | ★★ | — / 2076, 2073 | Part of the definition answers |
| DBMS vs GIS | ★ | — / 2074 | |
| History / origin of GIS | ★ | — / 2072 | |

## Unit 2 — Digital Mapping Concepts and Visualization (5 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| Map projection: types (cylindrical, conic, azimuthal), distortion, scale factor, UTM | ★★★ | 2081 B, 2082 B / 2072, 2073 (×2), 2075 (×2), 2076 | Asked in both new papers |
| Map elements / components, map design and layout, cartographic communication | ★★★ | 2081 B / 2069, 2073, 2074, 2076, Model Q. | |
| Coordinate systems, datum, reference systems (ITRS/ITRF), datum vs projection | ★★ | — / 2071, 2072, 2074, 2076, Model Q. | |
| Map scale and resolution | ★★ | 2081 B / 2074 | |
| Thematic maps | ★★ | 2082 B / — | |
| Map layers | ★ | — / 2071, 2072 | |
| Why digital mapping is needed | ★ | — / 2069 | |

## Unit 3 — Spatial Data Structure and Database Design (6 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| Geographic phenomena, objects vs fields, data modelling, spatial data types | ★★★ | 2082 B / 2069, 2072, 2075 (×2), 2076 (×2), Model Q. | |
| Raster vs vector data models (+ quadtree) | ★★★ | 2081 A / 2071, 2073, Model Q. | 7 marks of a Group A question |
| Spatial relationships and topology; spaghetti vs topological model | ★★ | 2081 B / 2069, 2076 | |
| DTM / DSM (digital terrain and surface models) | ★★ | — / 2071, 2072, 2074 | |
| Spatial database design and geodatabase | ★ | — / 2069 (×2), 2073 | |
| GIS data formats and data conversion | — | — | Syllabus topic, never asked |

## Unit 4 — Data Acquisition, Data Quality and Management (9 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| GPS / GNSS: how it works (trilateration), segments, errors; GPS vs RS / GIS | ★★★ | 2081 A / 2071, 2072, 2074, 2075 | |
| Remote sensing: process, components, active vs passive sensors | ★★★ | 2081 B, 2082 A / 2071, 2076 | Both new papers |
| Integration of RS and GNSS data into GIS | ★★★ | 2082 A / — | Part of the 2082 Group A question |
| Data quality: accuracy vs precision, quality components | ★★ | 2081 B / 2069, 2075, Model Q. | |
| Sources of GIS data and methods of data capture | ★★ | — / 2071, 2073, 2074, Model Q. | |
| Georeferencing vs digitization | ★★ | 2082 B / — | |
| Data preparation, conversion and integration | — | — | Never asked |

## Unit 5 — Spatial Analysis (10 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| Overlay analysis (point/line/polygon in polygon, raster overlay with operators), neighbourhood functions | ★★★ | 2081 A / 2071, 2073, 2075, 2076, Model Q. | |
| Raster analysis: local, focal, zonal operations (+ resampling, mosaic, clip, distance) | ★★★ | 2081 B, 2082 A / — | Both new papers; 10 marks in 2082 |
| Spatial interpolation techniques (IDW, kriging, spline, Thiessen, trend) | ★★★ | 2081 B, 2082 B / — | Both new papers |
| Buffering | ★★ | — / 2072, Model Q., + "buffer and overlay" 2075, 2076 | |
| Python script tools, ModelBuilder, PyQGIS | ★★ | 2082 B / — | |
| What is spatial analysis; geocoding | ★ | — / 2072, 2075, 2076 | |
| Network analysis, geostatistics, GIS modelling | — | — | Syllabus topics, never asked alone |

## Unit 6 — Introduction to Spatial Data Infrastructure (3 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| Metadata and clearinghouse (how it works, metadata components, data-sharing problems) | ★★★ | 2082 B / 2069, 2071, 2073, 2075, Model Q. | |
| SDI concept and components (critical factors) | ★★ | 2082 B / 2069, 2072, 2074 | |
| SDI architecture, interoperability, client-server, technologies | — | — | Never asked |
| Legal aspects of SDI | — | — | Never asked |

## Unit 7 — Open GIS (7 hrs)

| Topic | ★ | Asked (new / old) | Why |
|---|---|---|---|
| Web-based GIS (definition, architecture, benefits, uses) | ★★★ | 2081 B, 2082 A / 2072, 2076 | Both new papers |
| Open concept in GIS / Open GIS | ★★ | 2082 A / 2071, 2073 | |
| Open-source GIS software (QGIS, GRASS…): advantages and disadvantages | ★★ | 2082 B / 2074 | |
| Open-source GIS data (OSM, Landsat…) | ★★ | 2082 B / — | |
| GIS application case studies | ★ | (Nepal application questions are counted in Unit 1) | |

---

## Gaps
There are no class notes, so every artifact is written from the syllabus, Chang's *Introduction to GIS*, the ITC *Principles of GIS*
and the past questions. Each artifact carries a banner saying so.
