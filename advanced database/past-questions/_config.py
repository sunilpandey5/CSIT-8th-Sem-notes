"""Past-question configuration for Advanced Database (read by ../../_tools/build_pq.py).

Everything a human decides lives here: which papers exist, their marks, which
unit(s) each question belongs to, and which questions are "the same question"
asked again (CLUSTERS). Re-run `python _tools/build_pq.py "advanced database"`
after editing.

Question ids:
  * hamrocsit numeric ids for new-course papers (e.g. '61150')
  * 'o<year>-<n>' for old-course papers transcribed from Samriddhi ('o2076-3', 'o2072-1c')
"""

SUBJECT = 'Advanced Database'
SHORT = 'ADB'
UNIT_FILE = 'ADB-Unit-{n}.md'
HEADER = ('> **Tribhuvan University - IOST - B.Sc. CSIT, 8th Semester (CSC461 / syllabus CSC475)**  \n'
          '> Full Marks: 60 + 20 + 20  |  Pass Marks: 24 + 8 + 8  |  Time: 3 hrs')
OLD_HEADER = ('> **Tribhuvan University - IOST - B.Sc. CSIT, 7th Semester (CSc.401) - OLD COURSE**  \n'
              '> Advanced Database Management System  |  Full Marks: 60  |  Pass Marks: 24  |  Time: 3 hrs')

UNIT_NAMES = {
    1: 'Enhanced ER Model and Relational Model',
    2: 'Object and Object Relational Databases',
    3: 'Query Processing and Optimization',
    4: 'Distributed Databases, NoSQL Systems, and Big Data',
    5: 'Advanced Database Models, Systems, and Applications',
}

HAMROCSIT = 'https://hamrocsit.com/semester/eight/advanced-database/question-bank/{key}/'
SAMRIDDHI = 'https://samriddhicollege.edu.np/publication/b-sc-csit-eight-semester-old-questions/ (folder: CSC461 Advance Database, file "{file}")'

# ---------------------------------------------------------------------------
# New-course papers: text from hamrocsit (_hamrocsit.json), marks from the
# Samriddhi scans where the scan is readable. Marks are in paper order.
# ---------------------------------------------------------------------------
NEW_PAPERS = {
    '2079': {'title': '2079', 'samriddhi': 'ADBMS 2079 (docx)',
             'marks': ['5+5', '8+2', '1+3+6', '3.5+1.5', '5', '1.5+3.5', '5', '2+3', '1+4', '2+3', '2+3', '2×2.5']},
    '2080': {'title': '2080', 'samriddhi': 'Advanced Database_New2080',
             'marks': ['7+3', '3+7', '3+2+5', '3+2', '5', '2.5+2.5', '5', '2+3', '1+4', '5', '2.5+2.5', '2×2.5']},
    '2081': {'title': '2081', 'samriddhi': 'Advanced Database_Old Course_2081 (mislabelled; header says NEW COURSE)',
             'marks': ['5+5', '3+7', '7+3', '5', '1.5+3.5', '5', '5', '5', '1.5+3.5', '2+3', '2+3', '2×2.5']},
    '2082': {'title': '2082', 'samriddhi': 'Advance Database_New_2082',
             'marks': ['2+8', '3+7', '2+3+5', '5', '2.5+2.5', '5', '5', '5', '5', '5', '5', '5']},
    'model-set': {'title': 'Model Set', 'samriddhi': None, 'marks': None},
}

# ---------------------------------------------------------------------------
# Old-course papers (CSc.401, 7th semester ADBMS), transcribed from Samriddhi.
# Each entry: (number, text, marks). A number like '1a' is a sub-item of the
# preceding header row ('1', text, None) and is classified on its own.
# ---------------------------------------------------------------------------
OLD_PAPERS = {
    '2077': {'file': 'Advanced Database Management System 2077 (scan)', 'attempt': 'Attempt all questions. (10 × 6 = 60)', 'qs': [
        ('1', 'Discuss query optimization with suitable example. What is the importance of query optimization in database?', '4+2'),
        ('2', 'How can you convert an EER design to a relational design? Discuss with suitable example.', '6'),
        ('3', 'Discuss various type constructors used in object-oriented database. How are they used to create complex objects?', '4+2'),
        ('4', 'What is complex object? What is the difference between structured and unstructured complex objects?', '1+5'),
        ('5', 'Define object relational database. Discuss object relational features of SQL.', '1+5'),
        ('6', 'What is active database? Discuss generalized model for active databases.', '2+4'),
        ('7', 'Discuss how time is represented in temporal databases and compare the different time dimensions.', '3+3'),
        ('8', 'What is data mining? Discuss different types of knowledge discovered during data mining.', '1+5'),
        ('9', 'What is data warehouse? How does it differ from a database?', '2+4'),
        ('10', 'What is mobile database? Discuss mobile computing architecture in detail.', '1+5'),
    ]},
    '2076': {'file': 'Advanced Database Management System 2076 (scan)', 'attempt': 'Attempt all questions. (10 × 6 = 60)', 'qs': [
        ('1', 'What is query processing? How is it different from query optimization? Discuss cost estimation for relational algebra expressions.', '1+2+3'),
        ('2', 'What is data fragmentation? Discuss horizontal and vertical fragmentation in detail.', '1+5'),
        ('3', 'Why do we need extended ER modeling? Discuss class/subclass relationship with example.', '2+4'),
        ('4', 'How do object relational database support multi-valued and composite attributes? Discuss with example.', '6'),
        ('5', 'What are the uses of active database? Discuss active database with example.', '2+4'),
        ('6', 'Discuss mobile computing architecture. Discuss mobile data management in detail.', '3+3'),
        ('7', 'Why do we need temporal database? Discuss valid time, transaction time, and bi-temporal relations.', '2+4'),
        ('8', 'Discuss benefits and applications of data mining. How is classification different from clustering?', '3+3'),
        ('9', 'What is web service? Discuss SOAP in detail.', '2+4'),
        ('10', 'Write short notes on:', '2×3'),
        ('10a', 'Deductive database', None),
        ('10b', 'ODMG', None),
    ]},
    '2075': {'file': 'ADBMS 2075 (docx)', 'attempt': 'Attempt all questions. (10 × 6 = 60)', 'qs': [
        ('1', 'How do you increase performance of the database? Explain any one database-performance tuning technique with example.', '2+4'),
        ('2', 'What is query processing? How is it different from query optimization? Discuss heuristic query optimization.', '1+2+3'),
        ('3', 'What are the benefits of using distributed databases? Discuss different types of distributed database systems.', '3+3'),
        ('4', 'What are the benefits of using object oriented databases over relational databases? Discuss different type of constructors used in object oriented databases.', '2+4'),
        ('5', 'Define GIS. Discuss different data modeling and representation for GIS data.', '1+5'),
        ('6', 'Define multimedia database. Discuss benefits of multimedia databases. How do you query image database?', '1+2+3'),
        ('7', 'Discuss data warehouse and its functionality. Discuss association rule mining with example.', '3+3'),
        ('8', 'What is web service? Discuss SOAP in detail.', '2+4'),
        ('9', 'Write short notes on:', '2×3'),
        ('9a', 'Integrity constraint', None),
        ('9b', 'Mobile database', None),
    ]},
    '2074': {'file': 'ADBMS 2074 (docx)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'Explain the following terms:', None),
        ('1a', 'Data replication', None), ('1b', 'UML', None), ('1c', 'SQL:2003', None),
        ('1d', 'XPath', None), ('1e', 'SOAP', None), ('1f', 'Clustering', None),
        ('2', 'What is mobile computing? Explain its architecture.', None),
        ('3', 'Explain the process of EER to relational mapping with example.', None),
        ('4', 'Discuss the concept of encapsulation, and tell how it is used to create abstract data types.', None),
        ('5', 'What are the differences between structured and unstructured complex objects? Explain.', None),
        ('6', 'What is temporal database? Explain the terms date, time, timestamp, interval and period.', None),
        ('7', 'What is data warehouse? Explain the architecture for the functionality of data warehouse.', None),
        ('8', 'What is multimedia database? What are the nature of multimedia database and applications?', None),
        ('9', 'What is data mining? Discuss association rule mining with example.', None),
        ('10', 'What is GIS? What are GIS data operations?', None),
    ]},
    '2073': {'file': 'ADBMS 2073 (docx)', 'attempt': 'Attempt all questions. The questions are of equal value.', 'qs': [
        ('1', 'Discuss different constraints of specialization and generalization.', None),
        ('2', 'Draw an ER diagram for a hospital with a set of patients and a set of doctors. Associate with each patient a log of various tests and examinations conducted.', None),
        ('3', 'Define encapsulation. How is it used to create abstract data types?', None),
        ('4', 'What is versioning? Why is it important? What is the difference between versions and configurations?', None),
        ('5', 'What is object relational database? Discuss object relational features of SQL.', None),
        ('6', 'Define active database. Discuss some applications of active databases.', None),
        ('7', 'What are the differences between valid time, transaction time, and bi-temporal relations?', None),
        ('8', 'What is data mining? Discuss data mining as a part of knowledge discovery process.', None),
        ('9', 'What is data warehouse? Discuss the typical functionality of a data warehouse.', None),
        ('10', 'What is mobile database? Discuss the characteristics of mobile environments.', None),
    ]},
    '2072': {'file': 'ADBMS 2072 (docx)', 'attempt': 'Attempt all questions. The questions are of equal value.', 'qs': [
        ('1', 'Explain the following terms:', None),
        ('1a', 'Database performance tuning', None), ('1b', 'UML', None), ('1c', 'Subclass vs superclass', None),
        ('1d', 'XQuery', None), ('1e', 'Calendars', None), ('1f', 'Active database', None),
        ('2', 'What are query optimization techniques? Explain.', None),
        ('3', 'Differentiate between specialization and generalization with example.', None),
        ('4', 'How do single inheritance, multiple inheritance and selective inheritance differ?', None),
        ('5', 'What are the differences between structured and unstructured complex objects? Explain.', None),
        ('6', 'What are the object relational features that have been included in SQL-99?', None),
        ('7', 'Discuss how time is represented in temporal database and compare different time dimensions.', None),
        ('8', 'What are the differences and similarities between objects and literals in the ODMG Object Model?', None),
        ('9', 'Describe multimedia database. What are the different types of multimedia data that are available in current systems?', None),
        ('10', 'Explain XML schema and XML DTD.', None),
    ]},
    '2071': {'file': 'ADBMS 2071 (docx)', 'attempt': 'Attempt all questions. The questions are of equal value.', 'qs': [
        ('1', 'Explain the following terms:', None),
        ('1a', 'Data Warehouse', None), ('1b', 'Distribution Transparency', None), ('1c', 'XQuery', None),
        ('1d', 'Distributed transaction', None), ('1e', 'Knowledge base', None), ('1f', 'Classification and clustering', None),
        ('2', 'Distinguish multiple inheritance and selective inheritance in OO concepts.', None),
        ('3', 'Define state of an object. Distinguish between persistent and transient objects.', None),
        ('4', 'Discuss how time is represented in temporal databases and compare the different time dimensions.', None),
        ('5', 'What is the difference between structured and unstructured complex object? Differentiate identical versus equal objects with examples.', None),
        ('6', 'What are the advantages and disadvantages of OODBMS?', None),
        ('7', 'What are the differences and similarities between objects and literals in the ODMG object model?', None),
        ('8', 'Describe the main reasons for the potential advantage for distributed database. What additional functions does it have over centralized DBMS?', None),
        ('9', 'Describe the characteristics of mobile computing environment in detail.', None),
        ('10', 'Differentiate between XML schema and XML DTD with suitable example.', None),
    ]},
    '2070': {'file': 'ADBMS 2070 (docx)', 'attempt': 'Attempt all questions. The questions are of equal value.', 'qs': [
        ('1', 'Explain the following terms:', None),
        ('1a', 'Extent', None), ('1b', 'Temporal database', None), ('1c', 'Degree of homogeneity of DBMS', None),
        ('1d', 'XPath', None), ('1e', 'Classification and clustering', None), ('1f', 'OLAP', None),
        ('2', 'Draw an ER diagram for a hospital with a set of patients and a set of doctors. Associate with each patient a log of various tests and examinations conducted.', None),
        ('3', 'What is the difference between an object and a literal in the object oriented data model (OODM)? [word "literal" missing in the source copy]', None),
        ('4', 'What are the main differences between designing a relational database and an object database?', None),
        ('5', 'Discuss some applications of active database. How do spatial databases differ from regular database?', None),
        ('6', 'Write a schema that provides tags for a person\'s first name, last name, weight, and shoe size. Weight and shoe size tags should have attributes to designate measuring systems.', None),
        ('7', 'Distinguish between structured and unstructured complex objects.', None),
        ('8', 'What is data warehouse? List the characteristics of data warehouse.', None),
        ('9', 'What are the advantages and disadvantages of extending the relational data model by means of ORDBMS?', None),
        ('10', 'Enumerate the limitations of conventional database compared to multimedia database.', None),
    ]},
    '2069': {'file': 'ADBMS 2069 (docx)', 'attempt': 'Attempt all questions. The questions are of equal value.', 'qs': [
        ('1', 'Explain the following terms:', None),
        ('1a', 'Data mining', None), ('1b', 'ECA model', None), ('1c', 'Spatial database', None),
        ('1d', 'Specialization and generalization in an EER model', None), ('1e', 'XML and HTML', None), ('1f', 'GIS', None),
        ('2', 'How can you convert an EER design to relational design? Discuss with suitable example.', None),
        ('3', 'What is OID? How persistent objects are maintained in OO database?', None),
        ('4', 'Discuss the relative advantages of centralized and distributed database.', None),
        ('5', 'Describe different implementation issues with object relational database system.', None),
        ('6', 'Discuss the different techniques for executing equijoin of two files located at different sites. What main factors affect the cost of data transfer?', None),
        ('7', 'Differentiate between attributes and elements in XML. List some of the important attributes used in specifying elements in XML schema.', None),
        ('8', 'Distinguish object oriented database and object relational databases.', None),
        ('9', 'What is a data warehouse? How does it differ from a database?', None),
        ('10', 'Explain mobile computing architecture with suitable diagram.', None),
    ]},
}

# Files on Samriddhi that were not used, and why.
DISCARDED = [
    ('Advanced Database_Old Couse_2081', 'Actually a Data Warehousing and Data Mining (CSC451) old-course paper uploaded into the ADB folder.'),
    ('ADBMS 2075 ii', 'Actually an Advanced Java Programming (CSc.403) paper uploaded into the ADB folder.'),
]

# ---------------------------------------------------------------------------
# Unit classification. First unit = primary, rest = "also touches".
# [0] = topic is NOT in the current syllabus (old-course only).
# ---------------------------------------------------------------------------
CLASSIFY = {
    # 2079
    '37393': [1], '37397': [2], '37398': [4], '37400': [1], '37403': [1], '37408': [2],
    '37411': [3], '37416': [3], '37434': [4], '37435': [4], '37436': [5], '37441': [4, 5],
    # 2080
    '37452': [1], '37458': [2], '37459': [4], '37460': [1], '37461': [1], '37462': [2],
    '37481': [3], '37482': [3], '37483': [4], '37463': [4], '37484': [5], '37464': [4, 5],
    # 2081
    '61137': [2], '61136': [3], '61138': [4], '61142': [1], '61145': [1], '61147': [2],
    '61148': [3], '61150': [4], '61152': [4], '61153': [5], '61154': [5], '61157': [4, 5],
    # 2082
    '73467': [3], '73469': [4], '73474': [5], '73479': [4], '73475': [4, 3], '73480': [4],
    '73482': [1], '73487': [1], '73485': [1], '73494': [2], '73500': [1], '73503': [2],
    # model set
    '61438': [1], '61441': [4], '61442': [3], '61443': [1], '61445': [2], '61446': [2],
    '61447': [3], '61449': [4], '61450': [4], '61451': [5], '61452': [5], '61453': [1, 4],
    # old 2077
    'o2077-1': [3], 'o2077-2': [1], 'o2077-3': [2], 'o2077-4': [2], 'o2077-5': [2], 'o2077-6': [5],
    'o2077-7': [5], 'o2077-8': [0], 'o2077-9': [0], 'o2077-10': [0],
    # old 2076
    'o2076-1': [3], 'o2076-2': [4], 'o2076-3': [1], 'o2076-4': [2], 'o2076-5': [5], 'o2076-6': [0],
    'o2076-7': [5], 'o2076-8': [0], 'o2076-9': [0], 'o2076-10a': [5], 'o2076-10b': [2],
    # old 2075
    'o2075-1': [0], 'o2075-2': [3], 'o2075-3': [4], 'o2075-4': [2], 'o2075-5': [5], 'o2075-6': [5],
    'o2075-7': [0], 'o2075-8': [0], 'o2075-9a': [1], 'o2075-9b': [0],
    # old 2074
    'o2074-1a': [4], 'o2074-1b': [0], 'o2074-1c': [2], 'o2074-1d': [0], 'o2074-1e': [0], 'o2074-1f': [0],
    'o2074-2': [0], 'o2074-3': [1], 'o2074-4': [2], 'o2074-5': [2], 'o2074-6': [5], 'o2074-7': [0],
    'o2074-8': [5], 'o2074-9': [0], 'o2074-10': [5],
    # old 2073
    'o2073-1': [1], 'o2073-2': [1], 'o2073-3': [2], 'o2073-4': [0], 'o2073-5': [2], 'o2073-6': [5],
    'o2073-7': [5], 'o2073-8': [0], 'o2073-9': [0], 'o2073-10': [0],
    # old 2072
    'o2072-1a': [0], 'o2072-1b': [0], 'o2072-1c': [1], 'o2072-1d': [0], 'o2072-1e': [5], 'o2072-1f': [5],
    'o2072-2': [3], 'o2072-3': [1], 'o2072-4': [2], 'o2072-5': [2], 'o2072-6': [2], 'o2072-7': [5],
    'o2072-8': [2], 'o2072-9': [5], 'o2072-10': [0],
    # old 2071
    'o2071-1a': [0], 'o2071-1b': [4], 'o2071-1c': [0], 'o2071-1d': [4], 'o2071-1e': [5], 'o2071-1f': [0],
    'o2071-2': [2], 'o2071-3': [2], 'o2071-4': [5], 'o2071-5': [2], 'o2071-6': [2], 'o2071-7': [2],
    'o2071-8': [4], 'o2071-9': [0], 'o2071-10': [0],
    # old 2070
    'o2070-1a': [2], 'o2070-1b': [5], 'o2070-1c': [4], 'o2070-1d': [0], 'o2070-1e': [0], 'o2070-1f': [0],
    'o2070-2': [1], 'o2070-3': [2], 'o2070-4': [2], 'o2070-5': [5], 'o2070-6': [0], 'o2070-7': [2],
    'o2070-8': [0], 'o2070-9': [2], 'o2070-10': [5],
    # old 2069
    'o2069-1a': [0], 'o2069-1b': [5], 'o2069-1c': [5], 'o2069-1d': [1], 'o2069-1e': [0], 'o2069-1f': [5],
    'o2069-2': [1], 'o2069-3': [2], 'o2069-4': [4], 'o2069-5': [2], 'o2069-6': [0], 'o2069-7': [0],
    'o2069-8': [2], 'o2069-9': [0], 'o2069-10': [0],
}

# ---------------------------------------------------------------------------
# Repeat clusters: questions that ask the same thing. Each question appears in
# at most one cluster. The cluster's canonical wording is used in the artifact's
# past-question list; the repeat count = number of distinct papers in it.
# ---------------------------------------------------------------------------
CLUSTERS = {
    # Unit 1
    'eer-model':      ('Explain the features of the Enhanced ER (EER) model.', ['37452', '61438', 'o2076-3']),
    'spec-vs-gen':    ('Explain / differentiate specialization and generalization with example.', ['61443', 'o2072-3', 'o2069-1d']),
    'spec-constr':    ('Explain the constraints on specialization and generalization (disjoint vs overlap, total vs partial).', ['61142', '73482', '73485', 'o2073-1']),
    'super-sub':      ('Explain superclass/subclass (supertype/subtype) with an example.', ['73487', 'o2072-1c']),
    'aggregation':    ('What is aggregation? Explain with example.', ['37403', '37461']),
    'eer-to-rel':     ('How do you convert / map an EER design to a relational design? Illustrate with an example.', ['73500', 'o2077-2', 'o2074-3', 'o2069-2']),
    'er-hospital':    ('Draw an ER diagram for a hospital with patients, doctors and a log of tests.', ['o2073-2', 'o2070-2']),
    'hashing':        ('Why is hashing important / how does it improve database efficiency?', ['37460', '61145']),
    'indexing':       ('Why is indexing important? (multilevel index; short note on indexing)', ['37400', '61453']),
    # Unit 2
    'oodb-concepts':  ('Explain object database concepts / features / benefits of OODB.', ['37397', '61137', '61445', 'o2071-6']),
    'type-constr':    ('Discuss the type constructors used in object-oriented databases.', ['o2077-3', 'o2075-4']),
    'oodb-vs-ordb':   ('Compare object-oriented database with object-relational database.', ['37458', 'o2069-8']),
    'ordb-sql':       ('Define object-relational database. Discuss object-relational features of SQL.', ['o2077-5', 'o2073-5', 'o2072-6']),
    'odmg':           ('What is the ODMG object model?', ['37408', '37462', '61147', 'o2076-10b']),
    'obj-literal':    ('Differences and similarities between objects and literals in the ODMG object model.', ['o2072-8', 'o2071-7', 'o2070-3']),
    'complex-obj':    ('Difference between structured and unstructured complex objects.', ['o2077-4', 'o2074-5', 'o2072-5', 'o2071-5', 'o2070-7']),
    'encapsulation':  ('Discuss encapsulation and how it is used to create abstract data types.', ['o2074-4', 'o2073-3']),
    'inheritance':    ('Distinguish single, multiple and selective inheritance.', ['o2072-4', 'o2071-2']),
    'persistence':    ('Object persistence: persistent vs transient objects, naming and reachability, OID.', ['73503', 'o2071-3', 'o2069-3']),
    # Unit 3
    'heuristic':      ('What is heuristic query optimization? Explain the heuristics with an example.', ['73467', '61136', '37482', 'o2075-2']),
    'qp-vs-qo':       ('What is query processing? How is it different from query optimization?', ['37411', 'o2076-1']),
    'qo-need':        ('Why do we need query optimization? (with choice of execution plans / techniques)', ['37416', '61442', 'o2077-1', 'o2072-2']),
    'query-tree':     ('What is a query tree? What are its uses in query processing?', ['61148', '61447']),
    # Unit 4
    'ddb-benefits':   ('What is a distributed database? Benefits over a centralized database.', ['37398', '37459', 'o2075-3', 'o2071-8', 'o2069-4']),
    'transparency':   ('Types of transparency in distributed databases (+ distributed DB architecture).', ['73469', 'o2071-1b']),
    'fragmentation':  ('What is data fragmentation? Explain horizontal and vertical fragmentation with example.', ['37434', '37483', '61441', 'o2076-2']),
    'rep-alloc':      ('Discuss replication and allocation techniques for distributed database design.', ['73479', '61449', 'o2074-1a']),
    'nosql':          ('Why is NoSQL essential? Explain the features / characteristics of NoSQL systems.', ['37435', '37463', '73480']),
    'cap':            ('State / explain the CAP theorem.', ['61150', '73475', '37441']),
    'bigdata':        ('What is Big Data? What are its 3 V\'s? (short note)', ['61152', '37464']),
    # Unit 5
    'active-trigger': ('What is an active database? What are triggers? Explain with an example / uses.', ['37484', '61153', '37436', '73474', 'o2077-6', 'o2076-5', 'o2073-6', 'o2072-1f', 'o2070-5', 'o2069-1b']),
    'temporal':       ('Why do we need temporal databases? Explain valid time, transaction time and bi-temporal.', ['61452', 'o2077-7', 'o2076-7', 'o2074-6', 'o2073-7', 'o2072-7', 'o2071-4', 'o2070-1b', 'o2072-1e']),
    'spatial':        ('What is a spatial database? Why do we need it / how does it differ from regular databases?', ['61154', 'o2069-1c', 'o2075-5', 'o2074-10', 'o2069-1f']),
    'multimedia':     ('What is a multimedia database? Its contents, challenges and applications.', ['61451', 'o2075-6', 'o2074-8', 'o2072-9', 'o2070-10']),
    'deductive':      ('What is a deductive database? (short note)', ['o2076-10a', 'o2071-1e']),
}
