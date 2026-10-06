"""Past-question configuration for Geographical Information System (read by ../../_tools/build_pq.py).

GIS has no hamrocsit question bank and no class notes, so:
  * new-course text (2081, 2082) is transcribed here from the Samriddhi scans into NEW_TEXT;
  * old-course papers (CSc.459) come from Samriddhi (2069, 2071) and ictbyte (2069-2076 + an old model question).
Re-run `python _tools/build_pq.py gis` after editing.

Question ids:
  * 'n<paper>-<n>' for new-course papers ('n2082-7')
  * 'o<year>-<n>' for old-course papers ('o2073-8b'); 'omodel-<n>' for the old-course model question
"""

SUBJECT = 'Geographical Information System'
SHORT = 'GIS'
UNIT_FILE = 'GIS-Unit-{n}.md'          # no class notes, so these files do not exist and are skipped
HEADER = ('> **Tribhuvan University - IOST - B.Sc. CSIT, 8th Semester (CSC468 / syllabus CSC482)**  \n'
          '> Full Marks: 60 + 20 + 20  |  Pass Marks: 24 + 8 + 8  |  Time: 3 hrs')
OLD_HEADER = ('> **Tribhuvan University - IOST - B.Sc. CSIT, 8th Semester (CSc.459) - OLD COURSE**  \n'
              '> Geographic Information System  |  Full Marks: 60  |  Pass Marks: 24  |  Time: 3 hrs')
OLD_DESC = 'old CSc.459 Geographic Information System syllabus'
OLD_CODE = 'CSc.459 GIS'
NEW_CODE = 'CSC482'
OLD_SPAN = '2069–2076 + old model question'
NEW_SPAN = '2081–2082'
NOTES_SRC = 'the TU syllabus, standard GIS textbooks (Chang; ITC Principles of GIS) and the past questions'

UNIT_NAMES = {
    1: 'Introduction to GIS',
    2: 'Digital Mapping Concepts and Visualization',
    3: 'Spatial Data Structure and Database Design',
    4: 'Data Acquisition, Data Quality and Management',
    5: 'Spatial Analysis',
    6: 'Introduction to Spatial Data Infrastructure',
    7: 'Open GIS',
}

# write_new() prints "Sources: <HAMROCSIT>"; GIS's new papers come from Samriddhi scans instead.
HAMROCSIT = ('https://samriddhicollege.edu.np/publication/b-sc-csit-eight-semester-old-questions/ '
             '(folder: CSC468 Geographical Information System, {key} NEW COURSE scan)')
# Old papers come from two sites, so each paper's 'file' holds its full source line.
_SAM = 'https://samriddhicollege.edu.np/publication/b-sc-csit-eight-semester-old-questions/ (folder: CSC468 Geographical Information System)'
_ICT = 'https://ictbyte.com/b-sc-csit/b-sc-csit-old-question-collection-geographical-information-system-8th-semester/'
SAMRIDDHI = '{file}'

# ---------------------------------------------------------------------------
# New-course papers (CSC468, "NEW COURSE" in the header). Text and marks read from the scans.
# ---------------------------------------------------------------------------
NEW_PAPERS = {
    '2081': {'title': '2081', 'samriddhi': None,
             'marks': ['3+7', '2+2+6', '2+6+2', '3+2', '5', '5', '3+2', '5', '5', '5', '3+2', '2×2.5']},
    '2082': {'title': '2082', 'samriddhi': None,
             'marks': ['10', '4+3+3', '3+4+3', '5', '5', '5', '3+2', '5', '2+3', '5', '5', '2×2.5']},
}

_NEW = {
    '2081': [
        'Explain the functions of a GIS. Differentiate between raster and vector data models with illustrations.',
        'What is overlay operation? List application of overlay operation. How point in polygon, line in polygon and polygon on polygon are different from each other.',
        'How GPS is different from Remote Sensing? Explain how GPS works with illustrations. Mention the different errors in GPS.',
        'What are the differences between spatial and attribute data? How can spatial data join with attribute data? Explain.',
        'Differentiate between the accuracy and precision of data. Use diagrams to illustrate your answer.',
        'Differentiate between local and focal operations in raster data with suitable examples.',
        'Mention different types of map projection methods. Explain UTM projection system.',
        'Differentiate between spaghetti and topological vector data models with illustrations.',
        'Explain different types of interpolation techniques in GIS.',
        'Differentiate between active and passive sensor with examples.',
        'Define the web based GIS. Explain the benefits of web based GIS.',
        'Write short notes on: (a) Map elements (b) Map scale and resolution',
    ],
    '2082': [
        'Explain different operations that can be used to perform raster analysis.',
        'Describe RS and GNSS. How RS and GNSS data can be integrated in GIS? What are its practical implications?',
        'What is open concept in GIS? Explain web based GIS system. What are its uses?',
        'How does open source GIS data and open source software play a significant role in spatial data analysis? Explain.',
        'Explain the major components of SDI.',
        'Explain spatial interpolation techniques.',
        'How geo-referencing is carried out? How is it different from digitization?',
        'Explain the concept of geographic phenomena and data modeling.',
        'What is map projection? Explain how it works in GIS.',
        'Explain different functions of GIS.',
        'How python script tools can be used in GIS? Explain with an example.',
        'Write short notes on: (a) Metadata (b) Thematic map',
    ],
}


def _paper(key):
    ids = [f'n{key}-{i}' for i in range(1, 13)]
    return {'groups': [['Section A', 'Attempt any TWO questions.', ids[:3]],
                       ['Section B', 'Attempt any EIGHT questions.', ids[3:]]],
            'data': {q: {'rawtitle': t, 'link': ''} for q, t in zip(ids, _NEW[key])}}


NEW_TEXT = {k: _paper(k) for k in NEW_PAPERS}

# ---------------------------------------------------------------------------
# Old-course papers (CSc.459): all "Attempt any six questions (6 × 10 = 60)".
# (num, text, marks). A row whose id is not in CLASSIFY is a "write short notes" header.
# ---------------------------------------------------------------------------
_SIX = 'Attempt any six questions. (6 × 10 = 60)'
OLD_PAPERS = {
    '2069': {'file': _SAM + ', files GIS_2069 (pdf, docx); also ' + _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'Explain the GIS, application and its benefits.', None),
        ('2', 'Why digital mapping is necessary in GIS? Explain with practical example.', None),
        ('3', 'Differentiate between geographic phenomena and data modelling.', None),
        ('4', 'Explain the spatial database design with example.', None),
        ('5', 'What do you mean by spatial reference? Explain the quality aspects of spatial data.', None),
        ('6', 'Explain with example of metadata and clearing house.', None),
        ('7', 'Explain the system analysis and design of GIS.', None),
        ('8', 'Write short notes on (any two):', '5+5'),
        ('8a', 'Map elements', None),
        ('8b', 'Spatial relationship', None),
        ('8c', 'Geodatabase', None),
        ('8d', 'SDI', None),
    ]},
    '2071': {'file': _SAM + ', files GIS_2071 (pdf, docx); also ' + _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'Define GIS. Describe the role of GIS in a mountainous country like Nepal. Support your answer with a reference of an application.', '2+8'),
        ('2', 'What are various coordinate systems used in GIS applications? Describe them in brief.', '2+8'),
        ('3', 'What are raster and vector data? Differentiate between their properties with advantages and disadvantages.', None),
        ('4', 'What are the various sources of GIS data? Describe methods of data capture.', '2+8'),
        ('5', 'What do you mean by spatial analysis? How do you perform the raster overlay operations using relational operators? Explain with examples.', '2+8'),
        ('6', 'What is GPS? How does it work? What are various types of errors related to GPS data?', '2+4+4'),
        ('7', 'Explain how does a clearinghouse work? What problems do you face during the spatial data sharing?', '5+5'),
        ('8', 'Write short notes on (any two):', '5+5'),
        ('8a', 'DTM', None),
        ('8b', 'Remote sensing data', None),
        ('8c', 'Open GIS', None),
        ('8d', 'Layer', None),
    ]},
    '2072': {'file': _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'Explain the history development of GIS. What are the applications of GIS?', None),
        ('2', 'Explain the map projection with example.', None),
        ('3', 'Explain the spatial modeling with example.', None),
        ('4', 'Explain the GPS and remote sensing with example.', None),
        ('5', 'Why is spatial analysis important during the GIS implementation? Explain.', None),
        ('6', 'What do you mean by metadata? Explain the critical factors of spatial data infrastructure (SDI).', None),
        ('7', 'Explain the web based GIS system with example.', None),
        ('8', 'Write short notes on (any two):', '5+5'),
        ('8a', 'Map layers', None),
        ('8b', 'Digital terrain model', None),
        ('8c', 'ITRS', None),
        ('8d', 'Buffering', None),
    ]},
    '2073': {'file': _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'Define GIS as an Information System. How a country like Nepal can benefit from GIS? Describe its application in agriculture.', None),
        ('2', 'What is distortion? Describe various types of map projection along with free hand drawing.', None),
        ('3', 'What are raster and vector data? Differentiate between their properties with advantages and disadvantages.', None),
        ('4', 'What are various sources of GIS data? Describe methods of data capture.', None),
        ('5', 'What is a spatial overlay operator? Explain neighborhood functions that are being implemented in GIS software for analysis.', None),
        ('6', 'Define geodatabase. Explain characteristics of a good database design.', None),
        ('7', 'Explain how does a clearing house work? What problems do you face during the spatial data sharing?', None),
        ('8', 'Write short notes on (any two):', '5+5'),
        ('8a', 'Functional components of GIS', None),
        ('8b', 'UTM', None),
        ('8c', 'Map elements', None),
        ('8d', 'Open GIS', None),
    ]},
    '2074': {'file': _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'Write down the major differences between general database management system and GIS.', None),
        ('2', 'Define datum. What does it mean that Nepal lies in UTM Zone 45N? Explain.', None),
        ('3', 'What do you mean by Digital Surface Model (DSM)? Explain with example its application.', None),
        ('4', 'List down the various sources of GIS data. Explain any three of them in brief.', None),
        ('5', 'List and describe the major map components.', None),
        ('6', 'What location based services have you noticed in your everyday life? Describe the role of GPS in the modern world.', None),
        ('7', 'Write a few advantages and disadvantages of using free and open source GIS software tools with some examples.', None),
        ('8', 'Write short notes on:', '5+5'),
        ('8a', 'Map resolution', None),
        ('8b', 'SDI', None),
    ]},
    '2075': {'file': _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'What is GIS? Explain the use of GIS in a newly formed Municipality/Rural municipality under the new federal system in Nepal. How do you suggest to use it for their planning work?', None),
        ('2', 'What do you understand by spatial data model? Differentiate between coordinate system and projection system.', None),
        ('3', 'What do you understand by earth features? What are the different data models of representing the earth features?', None),
        ('4', 'What is projection? How is it different from a map? Explain scale factor.', None),
        ('5', 'What is geocoding? Explain spatial analysis with example.', None),
        ('6', 'What is geospatial metadata? Explain the various components of metadata.', None),
        ('7', 'What is distortion in projection? What are different types of distortion in projections?', None),
        ('8', 'Write short notes on (any two):', '5+5'),
        ('8a', 'Precision vs accuracy', None),
        ('8b', 'Buffer and overlaying', None),
        ('8c', 'GPS vs GIS', None),
    ]},
    '2076': {'file': _ICT, 'attempt': _SIX, 'qs': [
        ('1', 'Briefly explain the concept of GIS. What are the various components of GIS? How can GIS help for transport planning and traffic management?', None),
        ('2', 'Why do we need map in GIS? Explain the elements of map in brief.', None),
        ('3', 'What do you understand by earth features? What are the different data models of representing the earth features?', None),
        ('4', 'What do you mean by spatial data modelling? Explain spatial data types. What is geocoding? Explain spatial analysis with example.', None),
        ('5', 'What is remote sensing? Explain the components of remote sensing with diagram.', None),
        ('6', 'Explain web based GIS system with example.', None),
        ('7', 'What is scale factor? What are different types of distortion in projections?', None),
        ('8', 'Write short notes on (any two):', '5+5'),
        ('8a', 'Spatial data model vs GIS topology', None),
        ('8b', 'Buffer and overlaying', None),
        ('8c', 'Datum vs projection', None),
    ]},
    'model': {'title': 'Model Q.', 'file': _ICT + ' ("Model question")', 'attempt': _SIX, 'qs': [
        ('1', 'Explain the importance and applications of GIS. What will be your sound role in GIS development for Nepal?', None),
        ('2', 'What is your definition of geographic phenomena? Explain the phenomena types relating with boundaries.', None),
        ('3', 'Differentiate between vector and raster data structure. How do you implement irregular tessellation to form region quad tree? Explain with example.', None),
        ('4', 'How do you capture data for GIS? Briefly describe the operation of GPS system.', None),
        ('5', 'What is spatial overlay operator? Explain neighborhood functions that are being implemented in GIS software for analysis.', None),
        ('6', 'Explain cartographic communication process with its diagram. What are the components that make a map output attractive?', None),
        ('7', 'Explain how does a clearinghouse work? What problems do you face during the spatial data sharing?', None),
        ('8', 'Write notes on (any two):', '5+5'),
        ('8a', 'ITRS/ITRF for geo-referencing', None),
        ('8b', 'Spatial data quality', None),
        ('8c', 'GIS in Nepal: prospects and challenges', None),
        ('8d', 'Buffer zone generation', None),
    ]},
}

DISCARDED = [
    ('Duplicates', 'Samriddhi has 2069 and 2071 as both PDF and DOCX, and ictbyte repeats them; one copy each is used.'),
]

# ---------------------------------------------------------------------------
# Unit classification: primary unit first. [0] = old-course topic not in the current syllabus.
# ---------------------------------------------------------------------------
CLASSIFY = {
    # 2081 (new)
    'n2081-1': [3, 1], 'n2081-2': [5], 'n2081-3': [4], 'n2081-4': [1], 'n2081-5': [4], 'n2081-6': [5],
    'n2081-7': [2], 'n2081-8': [3], 'n2081-9': [5], 'n2081-10': [4], 'n2081-11': [7], 'n2081-12': [2],
    # 2082 (new)
    'n2082-1': [5], 'n2082-2': [4], 'n2082-3': [7], 'n2082-4': [7], 'n2082-5': [6], 'n2082-6': [5],
    'n2082-7': [4], 'n2082-8': [3], 'n2082-9': [2], 'n2082-10': [1], 'n2082-11': [5], 'n2082-12': [6, 2],
    # 2069
    'o2069-1': [1], 'o2069-2': [2], 'o2069-3': [3], 'o2069-4': [3], 'o2069-5': [4, 2], 'o2069-6': [6],
    'o2069-7': [0], 'o2069-8a': [2], 'o2069-8b': [3], 'o2069-8c': [3], 'o2069-8d': [6],
    # 2071
    'o2071-1': [1], 'o2071-2': [2], 'o2071-3': [3], 'o2071-4': [4], 'o2071-5': [5], 'o2071-6': [4],
    'o2071-7': [6], 'o2071-8a': [3], 'o2071-8b': [4], 'o2071-8c': [7], 'o2071-8d': [2],
    # 2072
    'o2072-1': [1], 'o2072-2': [2], 'o2072-3': [3, 5], 'o2072-4': [4], 'o2072-5': [5], 'o2072-6': [6],
    'o2072-7': [7], 'o2072-8a': [2], 'o2072-8b': [3], 'o2072-8c': [2], 'o2072-8d': [5],
    # 2073
    'o2073-1': [1], 'o2073-2': [2], 'o2073-3': [3], 'o2073-4': [4], 'o2073-5': [5], 'o2073-6': [3],
    'o2073-7': [6], 'o2073-8a': [1], 'o2073-8b': [2], 'o2073-8c': [2], 'o2073-8d': [7],
    # 2074
    'o2074-1': [1], 'o2074-2': [2], 'o2074-3': [3], 'o2074-4': [4], 'o2074-5': [2], 'o2074-6': [4],
    'o2074-7': [7], 'o2074-8a': [2], 'o2074-8b': [6],
    # 2075
    'o2075-1': [1], 'o2075-2': [3, 2], 'o2075-3': [3], 'o2075-4': [2], 'o2075-5': [5, 4], 'o2075-6': [6],
    'o2075-7': [2], 'o2075-8a': [4], 'o2075-8b': [5], 'o2075-8c': [4, 1],
    # 2076
    'o2076-1': [1], 'o2076-2': [2], 'o2076-3': [3], 'o2076-4': [3, 5], 'o2076-5': [4], 'o2076-6': [7],
    'o2076-7': [2], 'o2076-8a': [3], 'o2076-8b': [5], 'o2076-8c': [2],
    # old model question
    'omodel-1': [1], 'omodel-2': [3], 'omodel-3': [3], 'omodel-4': [4], 'omodel-5': [5], 'omodel-6': [2],
    'omodel-7': [6], 'omodel-8a': [2], 'omodel-8b': [4], 'omodel-8c': [1], 'omodel-8d': [5],
}

# ---------------------------------------------------------------------------
# Repeats: questions that ask the same thing. (canonical text, [qids])
# ---------------------------------------------------------------------------
CLUSTERS = {
    'gis-apps': ('Define GIS. Explain its applications and benefits (with reference to Nepal: mountains, agriculture, municipalities, transport).',
                 ['o2069-1', 'o2071-1', 'o2072-1', 'o2073-1', 'o2075-1', 'o2076-1', 'omodel-1', 'omodel-8c']),
    'functions': ('Explain the functions / functional components of GIS.',
                  ['n2082-10', 'o2073-8a']),
    'map-elements': ('Explain map elements / map components (why maps are needed, map design and layout, cartographic communication).',
                     ['n2081-12', 'o2069-8a', 'o2073-8c', 'o2074-5', 'o2076-2', 'omodel-6']),
    'layers': ('Write a short note on map layers.', ['o2071-8d', 'o2072-8a']),
    'projection': ('What is map projection? Types of projection, distortion, scale factor, UTM.',
                   ['n2081-7', 'n2082-9', 'o2072-2', 'o2073-2', 'o2073-8b', 'o2075-4', 'o2075-7', 'o2076-7']),
    'coord-datum': ('Coordinate systems, datum and reference systems (ITRS/ITRF); datum vs projection; Nepal in UTM zone 45N.',
                    ['o2071-2', 'o2074-2', 'o2076-8c', 'o2072-8c', 'omodel-8a']),
    'phenomena': ('Geographic phenomena and data modelling: earth features, spatial data models and data types.',
                  ['n2082-8', 'o2069-3', 'o2072-3', 'o2075-2', 'o2075-3', 'o2076-3', 'o2076-4', 'omodel-2']),
    'raster-vector': ('Differentiate raster and vector data models (properties, advantages, disadvantages; quadtree).',
                      ['n2081-1', 'o2071-3', 'o2073-3', 'omodel-3']),
    'topology': ('Spatial relationships and topology; spaghetti vs topological vector model.',
                 ['n2081-8', 'o2069-8b', 'o2076-8a']),
    'db-design': ('Spatial database design and the geodatabase (characteristics of good design).',
                  ['o2069-4', 'o2069-8c', 'o2073-6']),
    'dtm': ('Digital terrain / surface model (DTM, DSM) and its applications.', ['o2071-8a', 'o2072-8b', 'o2074-3']),
    'capture': ('Sources of GIS data and methods of data capture.', ['o2071-4', 'o2073-4', 'o2074-4', 'omodel-4']),
    'quality': ('Spatial data quality; accuracy vs precision.', ['n2081-5', 'o2069-5', 'o2075-8a', 'omodel-8b']),
    'gps': ('What is GPS (GNSS)? How does it work? GPS errors; GPS vs remote sensing / GIS; role of GPS.',
            ['n2081-3', 'o2071-6', 'o2072-4', 'o2074-6', 'o2075-8c']),
    'rs': ('Remote sensing: components, active vs passive sensors, RS data; integrating RS and GNSS into GIS.',
           ['n2081-10', 'n2082-2', 'o2071-8b', 'o2076-5']),
    'overlay': ('Overlay operations (point/line/polygon in polygon, raster overlay with operators) and neighbourhood functions; buffer and overlay.',
                ['n2081-2', 'o2071-5', 'o2073-5', 'o2075-8b', 'o2076-8b', 'omodel-5']),
    'buffer': ('Buffering / buffer-zone generation.', ['o2072-8d', 'omodel-8d']),
    'raster-ops': ('Raster analysis operations: local, focal, zonal and others.', ['n2081-6', 'n2082-1']),
    'interpolation': ('Spatial interpolation techniques.', ['n2081-9', 'n2082-6']),
    'spatial-analysis': ('What is spatial analysis and why is it important? Geocoding.', ['o2072-5', 'o2075-5']),
    'sdi': ('Spatial data infrastructure (SDI): components and critical factors.', ['n2082-5', 'o2069-8d', 'o2072-6', 'o2074-8b']),
    'clearinghouse': ('Metadata and clearinghouse: how a clearinghouse works, components of metadata, problems in spatial data sharing.',
                      ['n2082-12', 'o2069-6', 'o2071-7', 'o2073-7', 'o2075-6', 'omodel-7']),
    'web-gis': ('Web-based GIS: definition, working, benefits and uses.', ['n2081-11', 'n2082-3', 'o2072-7', 'o2076-6']),
    'open-source': ('Open GIS / open-source GIS software and data: role, advantages and disadvantages.',
                    ['n2082-4', 'o2071-8c', 'o2073-8d', 'o2074-7']),
}
