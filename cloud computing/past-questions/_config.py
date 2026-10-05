"""Past-question configuration for Introduction to Cloud Computing (read by ../../_tools/build_pq.py).

Everything a human decides lives here: which papers exist, their marks, which
unit(s) each question belongs to, and which questions are "the same question"
asked again (CLUSTERS). Re-run `python _tools/build_pq.py "cloud computing"`
after editing.

Question ids:
  * hamrocsit numeric ids for new-course papers (e.g. '60622')
  * '36947@2080': hamrocsit reuses id 36947 (load balancing) in both 2079 and 2080
  * 'o<year>-<n>' for old-course papers transcribed from Samriddhi ('o2076-3', 'o2071-10a')
"""

SUBJECT = 'Introduction to Cloud Computing'
SHORT = 'CC'
UNIT_FILE = 'CC-Unit-{n}.md'
HEADER = ('> **Tribhuvan University - IOST - B.Sc. CSIT, 8th Semester (CSC467 / syllabus CSC481)**  \n'
          '> Full Marks: 60 + 20 + 20  |  Pass Marks: 24 + 8 + 8  |  Time: 3 hrs')
OLD_HEADER = ('> **Tribhuvan University - IOST - B.Sc. CSIT, 8th Semester (CSc.458) - OLD COURSE**  \n'
              '> Cloud Computing  |  Full Marks: 60  |  Pass Marks: 24  |  Time: 3 hrs')
OLD_DESC = 'old CSc.458 Cloud Computing syllabus'
OLD_CODE = 'CSc.458 Cloud Computing'
NEW_CODE = 'CSC481'
OLD_SPAN = '2069–2081'

UNIT_NAMES = {
    1: 'Introduction to Cloud Computing',
    2: 'Cloud Computing Architecture',
    3: 'Cloud Virtualization Technology',
    4: 'Cloud Programming Models',
    5: 'Cloud Security',
    6: 'Cloud Platforms and Applications',
}

HAMROCSIT = 'https://hamrocsit.com/semester/eight/introduction-to-cloud-computing/question-bank/{key}/'
SAMRIDDHI = 'https://samriddhicollege.edu.np/publication/b-sc-csit-eight-semester-old-questions/ (folder: CSC467 Introduction to Cloud Computing, file "{file}")'

# ---------------------------------------------------------------------------
# New-course papers: text from hamrocsit (_hamrocsit.json), marks from the
# Samriddhi scans/docx. Marks are in paper order. 2080 has no Samriddhi copy.
# ---------------------------------------------------------------------------
NEW_PAPERS = {
    '2079': {'title': '2079', 'samriddhi': 'Cloud Computing 2079 (docx, CSC467)',
             'marks': ['2+8', '4+6', '2+2+6', '2+3', '5', '2+3', '5', '5', '3+2', '5', '5', '5']},
    '2080': {'title': '2080', 'samriddhi': None, 'marks': None},
    '2081': {'title': '2081', 'samriddhi': 'Introduction to Cloud Computing_2081 (NEW COURSE)',
             'marks': ['2+8', '2+8', '5+5', '5', '5', '5', '5', '5', '5', '5', '5', '5']},
    '2082': {'title': '2082', 'samriddhi': 'Introduction to Cloud Computing_New_2082',
             'marks': ['2+6+4', '2+5+3', '3+7', '5', '1+4', '5', '5', '5', '5', '1+4', '1+4', '5']},
    'model-set': {'title': 'Model Set', 'samriddhi': None, 'marks': None},
}

# ---------------------------------------------------------------------------
# Old-course papers (CSc.458 Cloud Computing, 8th semester), transcribed from
# Samriddhi. Each entry: (number, text, marks). '10a' etc. are sub-items of the
# preceding header row ('10', text, marks), each classified on its own.
# ---------------------------------------------------------------------------
OLD_PAPERS = {
    '2081': {'file': 'Cloud Computing_2081 (scan, header says OLD COURSE)', 'attempt': 'Attempt all questions. (10 × 6 = 60)', 'qs': [
        ('1', 'Explain about cloud computing deployment models and compare them.', '6'),
        ('2', 'Discuss about software as a service and its characteristics.', '6'),
        ('3', 'Explain the cloud data center and its applications.', '6'),
        ('4', 'What do you mean by service oriented architecture? Explain with example.', '6'),
        ('5', 'What do you understand by open source software? Explain its advantages.', '3+3'),
        ('6', 'Define disaster recovery. Differentiate between recovery point objective and recovery time objective.', '2+4'),
        ('7', 'Explain the role of virtualization in cloud computing with practical example.', '6'),
        ('8', 'What is managed service providers (MSP)? Explain the evolution of MSP model in cloud computing.', '2+4'),
        ('9', 'How internal/external and perimeterized/deperimeterized dimensions are defined in Jericho cube model.', '6'),
        ('10', 'Write short notes on (any two):', '2×3'),
        ('10a', 'Grid Computing', None),
        ('10b', 'Network Intrusion detection', None),
        ('10c', 'Security threats in cloud', None),
    ]},
    '2078': {'file': 'Cloud Computing 2078 (docx)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'Define cloud computing. Discuss the challenges in cloud computing environments.', '2+4'),
        ('2', 'Discuss the features that make cloud computing better than traditional on-premise computing.', '6'),
        ('3', 'How is grid computing architecture different than cloud computing architecture?', '6'),
        ('4', 'What is virtualization? How are cloud services based on the concept of virtualization?', '2+4'),
        ('5', 'Differentiate platform as a service, infrastructure as a service and software as a service with each other.', '6'),
        ('6', 'How managed service providers evolved as cloud service providers? How multi-purpose architectures have been adapted by them?', None),
        ('7', 'Define service-oriented architecture. Why is it defined as a black box and loosely coupled architecture?', '2+4'),
        ('8', 'What is intrusion detection? How are network intrusion detection systems implemented in cloud networks?', '1+5'),
        ('9', 'What is a disaster in cloud? How is disaster management done in cloud infrastructures?', '1+5'),
        ('10', 'Write short notes on:', '2×3'),
        ('10a', 'Jericho Cube Model', None),
        ('10b', 'Recovery Time Objective and Recovery Point Objective', None),
    ]},
    '2076': {'file': 'Cloud Computing 2076 (scan)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'How the term cloud has been instantiated in cloud computing? Discuss the benefits of adapting cloud computing environments.', '2+4'),
        ('2', 'What is the need for adapting hybrid cloud deployment model? How this model differs from public and private deployment models?', '2+4'),
        ('3', 'Discuss the various dimensions used by Jericho cloud model to describe cloud computing.', '6'),
        ('4', 'Describe the cloud services provided under Monitoring-as-a-Service.', '6'),
        ('5', 'What is communication as a service? What features are provided under this service? Mention advantages of this cloud service.', '2+2+2'),
        ('6', 'What is data center virtualization? Discuss the building blocks of data centers.', '2+4'),
        ('7', 'What is service oriented architecture? Mention its role in building cloud systems.', '3+3'),
        ('8', 'Discuss the security architecture, trust architecture and governance framework for ensuring cloud security controls.', '6'),
        ('9', 'Discuss different approaches used for ensuring host security in cloud networks.', '6'),
        ('10', 'Write short notes on:', '2×3'),
        ('10a', 'Amazon Web Services', None),
        ('10b', 'Grid Computing', None),
    ]},
    '2075': {'file': 'Cloud Computing 2075 (scan)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'How cloud computing is different than traditional on premise computing? How properties like elasticity and scalability influence cloud computing?', '3+3'),
        ('2', 'How cloud services can be deployed? In which scenario hybrid cloud model is better to deploy? How it can be used in cloud?', '1+3+2'),
        ('3', 'What is the use of grid computing? How computing in grid architecture differs from cloud architecture? Explain.', '2+4'),
        ('4', 'Mention the characteristics of Software-as-a-Service (SaaS). What implementation issues should be considered in SaaS?', '2+4'),
        ('5', 'What computing services are provided under PaaS? Discuss, with example, the concepts of perimeterized and deperimeterized dimensions in Jericho Cube Model.', '1+5'),
        ('6', 'What services can be provided under Communication-as-a-Service? Mention the advantages of using Communication-as-a-Service cloud model.', '3+3'),
        ('7', 'How data center virtualization is done? Discuss the various building blocks of data center.', '2+4'),
        ('8', 'Define SOA. How cloud services can be benefited by using the concepts of Service Oriented Architecture?', '6'),
        ('9', 'Why intrusion detection systems are implemented in cloud networks? How anomaly based intrusion detection system differs from signature based?', '3+3'),
        ('10', 'Define recovery point objective. How the geographical redundancy and organizational redundancy are used in cloud disaster recovery?', '2+4'),
    ]},
    '2074': {'file': 'Cloud Computing 2074 (docx + pdf)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'Define the term cloud in cloud computing. Conceptualize self-provisioning and de-provisioning capability in cloud computing?', '2+4'),
        ('2', 'What is para-virtualization? How virtualization is used to enforce cloud computing services?', '2+4'),
        ('3', 'Define cloud migration. What are the reasons for the companies to migrate from traditional computing environment to cloud computing environments?', '6'),
        ('4', 'What do you mean by anything-as-a-service? How External and Internal dimension in Jericho cloud cube model differs from the Proprietary and Open dimension?', '1+5'),
        ('5', 'Explain how services like early detection, log centralization and continuous system patching are provided under Monitoring-as-a-Service?', '6'),
        ('6', 'Mention the similarities and dissimilarities between managed service providers / cloud service providers. How organizations can get benefited by virtualizing the data centers?', '4+2'),
        ('7', 'Why cloud services are designed based on the loosely coupled component principle of Service Oriented Architecture? How SOA is used in designing cloud services?', '3+3'),
        ('8', 'What is host security? Discuss various approaches for ensuring host security in cloud networks.', '6'),
        ('9', 'Why it is important to assess the concept of recovery time objective in disaster recovery? How disaster recovery is done in cloud infrastructure?', '2+4'),
        ('10', 'Discuss the various services provided under Infrastructure-as-a-Service (IaaS).', '6'),
    ]},
    '2073': {'file': 'Cloud_2073 (docx + pdf)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'What do you mean by cloud? Describe about the basic characteristics of cloud.', '1+5'),
        ('2', 'What type of deployment models can be adopted in cloud computing? Describe each of them with suitable example.', '6'),
        ('3', 'Discuss the capabilities that the cloud users can get through Platform-as-a-Service (PaaS). Also mention the key characteristics of PaaS.', '3+3'),
        ('4', 'How the Jericho Cloud Cube model dimensions like perimeterised, de-perimeterised and proprietary, open differentiate the cloud formations from each other?', '6'),
        ('5', 'What do you mean by Service Oriented Architecture? How can you characterize Service Oriented Architecture?', '2+4'),
        ('6', 'What are the Managed Service Providers (MSP)? Discuss the evolution of MSP Model to Cloud Computing.', '2+4'),
        ('7', 'Define virtualization. What is the role of virtualization in cloud computing?', '2+4'),
        ('8', 'What do you mean by an intrusion in a cloud network? How intrusions in cloud networks are detected?', '2+4'),
        ('9', 'How data segmentation and credential management ensures host security in a cloud? Explain with suitable example.', '6'),
        ('10', 'Write short notes on (any two):', '3×2'),
        ('10a', 'Risk Assessment in Cloud', None),
        ('10b', 'Role of open source software in cloud computing', None),
        ('10c', 'Grid Computing', None),
    ]},
    '2072': {'file': 'Cloud_2072 (docx + pdf)', 'attempt': 'Attempt all questions. (10 × 6 = 60)', 'qs': [
        ('1', 'Explain the components of cloud computing.', '6'),
        ('2', 'Explain the platform as a service (PaaS) and its characteristics.', '6'),
        ('3', 'Explain the cloud data center and its applications.', '6'),
        ('4', 'Explain the software as a service and its characteristics.', '6'),
        ('5', 'Explain the service provided by the Amazon EC2 service from user perspective.', '6'),
        ('6', 'Explain the service oriented architecture (SOA) and its characteristics.', '6'),
        ('7', 'Explain the Jericho cloud cube model.', '6'),
        ('8', 'Explain the cloud security challenges.', '6'),
        ('9', 'What do you mean by network intrusion detection?', '6'),
        ('10', 'Explain the disaster recovery planning in cloud system.', '6'),
    ]},
    '2071': {'file': 'Cloud_2071 (docx + pdf), first paper in the file', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'How grid computing differs from cloud computing? Justify what the self-service provisioning and multitenancy properties of cloud computing means?', '1+3'),
        ('2', 'Describe the possible services that can be achieved through Infrastructure-as-a-Service (IaaS).', '6'),
        ('3', 'What do you mean by Elastic IP Addressing? Describe how Elastic IPs work in cloud services.', '2+4'),
        ('4', 'Discuss about the planning needed for building the Service Oriented Architecture.', '6'),
        ('5', 'What are the Managed Service Providers (MSP)? Discuss the evolution of MSP Model to Cloud Computing.', '2+4'),
        ('6', '"Virtualization is the key to cloud computing". Justify this statement with proper arguments. How hypervisors are used in cloud computing services?', '4+2'),
        ('7', 'Explain the different types of implementing Network Intrusion Detection Systems in cloud.', '6'),
        ('8', 'What can be the impact of disasters in cloud? How geographic redundancy and organizational redundancy ensures disaster recovery in cloud services.', '2+4'),
        ('9', 'Discuss how security architecture and trust architecture ensure security of cloud service networks.', '6'),
        ('10', 'Write short notes on (any two):', '3×2'),
        ('10a', 'Jericho Cube Model', None),
        ('10b', 'Role of open source software in cloud computing', None),
        ('10c', 'Utility Computing', None),
    ]},
    '2071b': {'title': '2071-II', 'file': 'Cloud_2071 (docx + pdf), second paper in the same file (also headed 2071)', 'attempt': 'Attempt all questions.', 'qs': [
        ('1', 'How can you define cloud service? Describe the characteristics of a cloud service.', '2+4'),
        ('2', 'Differentiate between each of private, public and hybrid cloud models with suitable examples.', '6'),
        ('3', 'What is the role of Early Detection and Intelligent Log Centralization and Analysis services in Monitoring-as-a-Service (MaaS) Model?', '6'),
        ('4', 'What are the benefits of using Software-as-a-Service (SaaS) Model? Briefly discuss about the maturity levels of SaaS architecture.', '2+4'),
        ('5', 'What do you mean by Service Oriented Architecture (SOA)? How cloud services get benefited by SOA?', '2+4'),
        ('6', 'What are the Managed Service Providers (MSP)? Discuss the evolution of MSP Model to Cloud Computing.', '2+4'),
        ('7', 'What is the need of data center virtualization? What are the benefits of data center virtualization?', '6'),
        ('8', 'Explain the different approaches for enforcing host security in a cloud environment.', '6'),
        ('9', 'What do you mean by disaster recovery? How recovery point objective differs from recovery time objective?', '2+4'),
        ('10', 'Write short notes on (any two):', '3×2'),
        ('10a', 'Data Segmentation and Credential Management', None),
        ('10b', 'Role of open source software in cloud computing', None),
        ('10c', 'Grid Computing', None),
    ]},
    '2069': {'file': 'Cloud_2069 (docx + pdf)', 'attempt': 'Attempt all questions. (10 × 6 = 60)', 'qs': [
        ('1', 'Explain the cloud computing model and its benefits.', '6'),
        ('2', 'Explain the cloud deployment models.', '6'),
        ('3', 'What are the differences between public clouds and private clouds?', '6'),
        ('4', 'What are the implementation issues on SaaS? Explain.', '6'),
        ('5', 'Explain the platform as a service and its challenges.', '6'),
        ('6', 'Explain the data center virtualization.', '6'),
        ('7', 'What do you mean by service oriented architecture (SOA)? Explain with example.', '6'),
        ('8', 'How can you design the security architecture in cloud? Explain.', '6'),
        ('9', 'Explain the process of implementation of Network Intrusion detection.', '6'),
        ('10', 'Explain the disaster recovery planning of cloud computing.', '6'),
    ]},
}

# Files on Samriddhi that were not used as separate papers, and why.
DISCARDED = [
    ('Cloud Computing 2079 (docx)', 'Same paper as the new-course 2079 on hamrocsit (CSC467 header); used only for its marks.'),
    ('Introduction to Cloud Computing_2081 / _New_2082', 'Same papers as hamrocsit 2081 / 2082; used only for their marks.'),
    ('Cloud_2069/2071/2072/2073, Cloud Computing 2074 (pdf copies)', 'Duplicate PDF copies of the docx files with the same questions.'),
]

# ---------------------------------------------------------------------------
# Unit classification. First unit = primary, rest = "also touches".
# [0] = topic is NOT in the current CSC481 syllabus (old-course only):
#       Jericho cube, managed service providers, disaster recovery / RPO / RTO,
#       communication-as-a-service, open-source software, elastic IP, cloud data center.
# Kept as on-syllabus (mapped to the closest current topic):
#       grid / utility computing -> Unit 1 (evolution); data-center virtualization -> Unit 3
#       (server virtualization); network intrusion detection, Monitoring-as-a-Service -> Unit 5
#       (security monitoring); host security -> Unit 5 (VM security).
# ---------------------------------------------------------------------------
CLASSIFY = {
    # 2079
    '36939': [1, 2], '36940': [4], '36944': [3], '36945': [1], '36946': [2], '36947': [3],
    '36949': [5], '37019': [5], '36950': [6], '37014': [6], '37016': [6], '37017': [6],
    # 2080
    '37056': [2, 1], '37062': [4], '37066': [3], '37105': [1], '37106': [2], '36947@2080': [3],
    '37114': [5], '37023': [5], '37026': [6], '37029': [6], '37030': [6], '37031': [6],
    # 2081
    '60331': [2, 1], '60622': [4], '60637': [6], '60644': [1], '60649': [1], '60651': [1, 2],
    '60653': [2], '60664': [3], '60669': [5], '60672': [5], '60677': [5], '60684': [6],
    # 2082
    '73616': [1, 2], '73622': [3], '73551': [4], '73552': [1], '73553': [2], '73554': [3],
    '73556': [5], '73558': [5], '73559': [2], '73560': [6], '73605': [6], '73617': [6],
    # model set
    '61314': [1], '61321': [2, 3], '61326': [4], '61333': [1], '61334': [2], '61335': [3],
    '61336': [4], '61337': [5], '61338': [6], '61339': [6], '61346': [6], '61342': [5],
    # old 2081
    'o2081-1': [1, 2], 'o2081-2': [2], 'o2081-3': [0], 'o2081-4': [2], 'o2081-5': [0], 'o2081-6': [0],
    'o2081-7': [3], 'o2081-8': [0], 'o2081-9': [0], 'o2081-10a': [1], 'o2081-10b': [5], 'o2081-10c': [5],
    # old 2078
    'o2078-1': [1], 'o2078-2': [1], 'o2078-3': [1], 'o2078-4': [3], 'o2078-5': [2], 'o2078-6': [0],
    'o2078-7': [2], 'o2078-8': [5], 'o2078-9': [0], 'o2078-10a': [0], 'o2078-10b': [0],
    # old 2076
    'o2076-1': [1], 'o2076-2': [1, 2], 'o2076-3': [0], 'o2076-4': [5], 'o2076-5': [0], 'o2076-6': [3],
    'o2076-7': [2], 'o2076-8': [5], 'o2076-9': [5], 'o2076-10a': [6], 'o2076-10b': [1],
    # old 2075
    'o2075-1': [1], 'o2075-2': [1, 2], 'o2075-3': [1], 'o2075-4': [2], 'o2075-5': [2], 'o2075-6': [0],
    'o2075-7': [3], 'o2075-8': [2], 'o2075-9': [5], 'o2075-10': [0],
    # old 2074
    'o2074-1': [1], 'o2074-2': [3], 'o2074-3': [1], 'o2074-4': [0], 'o2074-5': [5], 'o2074-6': [0],
    'o2074-7': [2], 'o2074-8': [5], 'o2074-9': [0], 'o2074-10': [2],
    # old 2073
    'o2073-1': [1], 'o2073-2': [1, 2], 'o2073-3': [2], 'o2073-4': [0], 'o2073-5': [2], 'o2073-6': [0],
    'o2073-7': [3], 'o2073-8': [5], 'o2073-9': [5], 'o2073-10a': [5], 'o2073-10b': [0], 'o2073-10c': [1],
    # old 2072
    'o2072-1': [2], 'o2072-2': [2], 'o2072-3': [0], 'o2072-4': [2], 'o2072-5': [6], 'o2072-6': [2],
    'o2072-7': [0], 'o2072-8': [5], 'o2072-9': [5], 'o2072-10': [0],
    # old 2071
    'o2071-1': [1], 'o2071-2': [2], 'o2071-3': [0], 'o2071-4': [2], 'o2071-5': [0], 'o2071-6': [3],
    'o2071-7': [5], 'o2071-8': [0], 'o2071-9': [5], 'o2071-10a': [0], 'o2071-10b': [0], 'o2071-10c': [1],
    # old 2071-II
    'o2071b-1': [1], 'o2071b-2': [1, 2], 'o2071b-3': [5], 'o2071b-4': [2], 'o2071b-5': [2], 'o2071b-6': [0],
    'o2071b-7': [3], 'o2071b-8': [5], 'o2071b-9': [0], 'o2071b-10a': [5], 'o2071b-10b': [0], 'o2071b-10c': [1],
    # old 2069
    'o2069-1': [1], 'o2069-2': [1, 2], 'o2069-3': [2], 'o2069-4': [2], 'o2069-5': [2], 'o2069-6': [3],
    'o2069-7': [2], 'o2069-8': [5], 'o2069-9': [5], 'o2069-10': [0],
}

# ---------------------------------------------------------------------------
# Repeat clusters: questions that ask the same thing. Each question appears in
# at most one cluster. Repeat count = number of distinct papers in the cluster.
# ---------------------------------------------------------------------------
CLUSTERS = {
    # Unit 1
    'deployment':     ('Define cloud / cloud computing and discuss the cloud deployment models (types of cloud) with their usages.',
                       ['36939', '73616', 'o2081-1', 'o2073-2', 'o2071b-2', 'o2069-2']),
    'hybrid':         ('When should hybrid (and community) cloud be adopted? How does hybrid differ from public and private cloud?',
                       ['60651', 'o2076-2', 'o2075-2']),
    'characteristics': ('Explain the characteristics / properties of cloud computing (on-demand self-service, elasticity...).',
                       ['60644', 'o2073-1', 'o2071b-1', 'o2074-1']),
    'evolution':      ('Define cloud and explain the evolution of cloud computing (+ advantages).', ['73552', '61314']),
    'benefits':       ('What are the advantages / benefits of cloud computing?', ['37105', 'o2076-1', 'o2069-1']),
    'challenges':     ('What are the challenges of cloud computing / of adapting to the cloud environment?', ['60649', 'o2078-1']),
    'adoption':       ('What is cloud adoption (migration)? What factors lead organizations to adopt the cloud?', ['36945', 'o2074-3']),
    'on-premise':     ('How is cloud computing different from / better than traditional on-premise computing?', ['o2078-2', 'o2075-1']),
    'grid':           ('Grid computing: what it is and how it differs from cloud computing (short note).',
                       ['o2081-10a', 'o2078-3', 'o2076-10b', 'o2075-3', 'o2073-10c', 'o2071-1', 'o2071b-10c']),
    # Unit 2
    'service-models': ('Define cloud services. Describe IaaS, PaaS and SaaS with examples (differentiate them).',
                       ['37056', '60331', '61321', 'o2078-5']),
    'paas':           ('Describe the services / capabilities and characteristics of Platform-as-a-Service.',
                       ['36946', 'o2075-5', 'o2073-3', 'o2072-2', 'o2069-5']),
    'saas':           ('Explain Software-as-a-Service: its characteristics, benefits and implementation issues.',
                       ['o2081-2', 'o2075-4', 'o2072-4', 'o2071b-4', 'o2069-4']),
    'iaas':           ('Discuss the services provided under Infrastructure-as-a-Service (IaaS).', ['o2074-10', 'o2071-2']),
    'public-private': ('Differentiate public cloud from private cloud.', ['61334', 'o2069-3']),
    'soa':            ('What is SOA? Why and how are cloud applications designed with SOA (loosely coupled components)?',
                       ['37106', '60653', '73553', 'o2081-4', 'o2078-7', 'o2076-7', 'o2075-8', 'o2074-7', 'o2073-5',
                        'o2072-6', 'o2071-4', 'o2071b-5', 'o2069-7']),
    # Unit 3
    'virt-types':     ('What is virtualization? Discuss the different types of virtualization.', ['36944', '60664']),
    'impl-levels':    ('Discuss the implementation levels of virtualization structures (+ significance, benefits, infrastructure requirements).',
                       ['37066', '73622']),
    'virt-role':      ('What is the role of virtualization in cloud computing ("virtualization is the key to cloud")?',
                       ['o2081-7', 'o2078-4', 'o2074-2', 'o2073-7', 'o2071-6']),
    'hypervisor':     ('Explain the different types of hypervisors.', ['73554', '61335']),
    'load-balancing': ('What is load balancing? How is load balancing done?', ['36947', '36947@2080']),
    'dc-virt':        ('What is data center virtualization? Its need, benefits and building blocks.',
                       ['o2076-6', 'o2075-7', 'o2071b-7', 'o2069-6']),
    # Unit 4
    'mapreduce':      ('What is MapReduce? Explain map, shuffle & sort and reduce with an example (+ enterprise batch processing).',
                       ['60622', '73551', '61326']),
    'thread':         ('What is a thread? How is thread programming done, and how does a thread differ from a task?',
                       ['37062', '61336']),
    # Unit 5
    'sec-issues':     ('Discuss the cloud security issues / threats / challenges and risks.',
                       ['37114', '60669', '61337', 'o2081-10c', 'o2072-8']),
    'sec-arch':       ('Describe the security architecture design in cloud (guidelines and principles).',
                       ['37019', '73556', 'o2076-8', 'o2071-9', 'o2069-8']),
    'sec-mech':       ('What security mechanisms are implemented to secure a cloud environment?', ['60677', '73558']),
    'monitoring':     ('How is security monitoring done in the cloud (Monitoring-as-a-Service: early detection, log centralization)?',
                       ['60672', 'o2076-4', 'o2074-5', 'o2071b-3']),
    'ids':            ('Network intrusion detection in the cloud: how intrusions are detected (anomaly vs signature based).',
                       ['o2081-10b', 'o2078-8', 'o2075-9', 'o2073-8', 'o2072-9', 'o2071-7', 'o2069-9']),
    'host-sec':       ('How is virtual machine (host) security enforced in the cloud?', ['61342', 'o2076-9', 'o2074-8', 'o2071b-8']),
    'data-seg':       ('Data segmentation and credential management for host security.', ['o2073-9', 'o2071b-10a']),
    # Unit 6
    'bucket':         ('What is a bucket in Amazon S3? How is a bucket created / addressed?', ['36950', '61338']),
    'appengine':      ('Google App Engine: how developers use it, and its core components.', ['37014', '37029']),
    'azure':          ('Explain the services of the Azure platform (storage services, Azure shell, monitoring).', ['37016', '37030', '73605']),
    'aneka':          ('Aneka: architecture, the Aneka container and the services hosted in it.', ['60637', '73560', '61346']),
    'aws-ec2':        ('Amazon Web Services / Amazon EC2 and its features.', ['37026', 'o2076-10a', 'o2072-5']),
    'sci-apps':       ('Describe the scientific applications of cloud computing (e.g. remote ECG monitoring).', ['37017', '60684']),
    'biz-apps':       ('How are cloud platforms used in business and consumer applications?', ['73617', '61339', '37031']),
}
