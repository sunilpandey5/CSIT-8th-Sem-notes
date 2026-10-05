# UNIT-2: Cloud Computing Architecture

> *Syllabus: 6 Hrs.* · Source: `pdf notes/CC-Unit-2.pdf` (6 pages, handwritten pages 8–13)
>
> *Transcriber note:* in the PDF the page order is 8, 9, **11, 10**, 12, 13. This file follows the handwritten page numbers.

---

## # Platform as a Service (PaaS) *[Imp]*

*(Introduction of PaaS already discussed in Unit-1.)*

### Key Features of PaaS  *(OR: Services of PaaS)*
- → It offers a **browser-based development environment**.
- → It provides built-in **security, scalability and web services**.
- → It provides built-in tools for defining **workflow, approval process, and business rules**.
- → It is easy to **integrate** with other applications.
- → It provides a **web services interface** to connect applications outside the platform.

### Benefits of PaaS
- → Minimal development time.
- → Multiple programming language support.
- → Enhanced collaboration.

---

## # Software as a Service (SaaS) *[Imp]*

*(Introduction of SaaS also already discussed in Unit-1.)*

### Key Features of SaaS
- → Software and apps are delivered to consumers via a **subscription model** by SaaS companies.
- → Data is secure in the cloud; **failure of equipment does not result in data loss**.
- → Resources may be **scaled** based on requirements.
- → Applications may be **accessed from anywhere** with an internet-connected device.

### Benefits of SaaS
- → Affordable.
- → Accessibility from anywhere.
- → Ready to use.

---

## # Infrastructure as a Service (IaaS) *[Imp]*

*(Introduction of IaaS also already discussed in Unit-1.)*

### Key Features of IaaS
- → Instead of purchasing hardware completely, users **pay for IaaS on demand**.
- → Infrastructure is **scalable** depending on processing and storage needs.
- → Saves enterprises the costs of buying and maintaining their hardware.
- → Because data is on the cloud, there can be **no single point of failure**.

### Benefits of IaaS
- → Minimize costs.
- → Enhanced scalability.
- → Simple deployment.

---

## # Deployment Models of Cloud

1. Public cloud
2. Private cloud
3. Hybrid cloud
4. Community cloud

→ Already discussed in Unit-1 with pros and cons. *(Side note: "In addition you can have a look at detailed diagrams or architectures of these in the book.")*

---

## # Cloud Computing Architecture

```
            ┌──────────────────────┐      ┌───────────────────────────────────┐
  ┐      ┌  │   User Application   │ ───▶ │ Cloud applications                │
  │      │  └──────────▲───────────┘      │ (social computing, scientific     │
  │      │             │                  │  computing)                       │
  │      │  ┌──────────┴───────────┐      ├───────────────────────────────────┤
  │ PaaS │  │ User Level Middleware│ ───▶ │ Cloud programming environment &   │
 SaaS    │  └──────────▲───────────┘      │ tools (Web 2.0, libraries, scripts)│
  │  ┐   │             │                  ├───────────────────────────────────┤
  │  │   │  ┌──────────┴───────────┐      │ Cloud hosting platform (SLA       │
  │ IaaS │  │   Core Middleware    │ ───▶ │ management, monitoring, accounting)│
  │  │   │  └──────────▲───────────┘      ├───────────────────────────────────┤
  │  │   │  ┌──────────┴───────────┐      │ Cloud resources (hardware,        │
  ┘  ┘   ┘  │ System Infrastructure│ ───▶ │ software, database)               │
            └──────────────────────┘      └───────────────────────────────────┘
```
*Fig: Cloud computing architecture.* Brackets on the left: **IaaS** covers System Infrastructure + Core Middleware; **PaaS** covers IaaS + User-Level Middleware; **SaaS** covers everything up to User Application.

> **# If asked in exam:** describe in short about the figure above and describe in short about IaaS, PaaS and SaaS.

---

## # Cloud Design and Implementation using SOA

Cloud design and implementation using **Service-Oriented Architecture (SOA)** involves taking advantage of the benefits of cloud computing to design, deploy and manage services in a distributed environment. SOA is an architectural approach that promotes **modular, loosely coupled services that can be reused and composed** to build complex applications.

Following are the key steps involved in designing and implementing a cloud solution using SOA:

1. **Identify service boundaries:**
   - ↳ Analyze the system requirements and identify logical boundaries for different services.
   - ↳ Define responsibilities and scope of each service.
2. **Define service contracts:**
   - ↳ Specify the interfaces and contracts for each service, including message formats, protocols, and service-level agreements (SLAs).
3. **Implement services:**
   - ↳ Services can be implemented using various technologies and languages, such as RESTful APIs, SOAP, or microservices.
4. **Deploy services in the cloud:**
   - ↳ Choose a cloud platform that supports our service deployment requirements. Platforms like AWS, Azure etc.
5. **Implement service governance:**
   - ↳ Establish policies and procedures for managing the lifecycle of services.
6. **Implement service composition:**
   - ↳ Compose services to create larger business processes or applications.
7. **Implement security measures:**
   - ↳ Apply appropriate security measures to protect the services and data in the cloud.
8. **Monitor and manage services:**
   - ↳ Implement monitoring and management tools to track the performance, availability, and usage of deployed services.

---

## # Security *[Imp]*

Security is defined as **preservation of confidentiality, integrity, and availability** of information. It involves other properties in addition such as authenticity, accountability, non-repudiation and reliability. Security in cloud computing refers to the measures and practices implemented to protect data, applications, and infrastructure in cloud environments. Security measures are crucial to safeguard against potential threats and risks. Organizations must carefully assess and implement appropriate security measures based on their specific requirements and the sensitivity of the data and applications being stored and processed in the cloud.

Key aspects of security are: **data encryption, identity and access management, vulnerability management, data backup and recovery** etc.

## # Trust and Privacy *[Imp]*

**Trust** refers to the confidence, reliance, and belief that one person or entity has in another person or organization. Trust in cloud computing refers to the confidence, reliance, and belief towards cloud services and its infrastructures. Trust is a **broader notion than security** that involves human psychology, brand loyalty and friendliness. Establishing trust is essential to encourage the adoption and utilization of cloud services. Key factors that contribute to trust include: **security measures, data privacy, service reliability and availability, data ownership and control** etc.

**Privacy** is the ability to keep information and activities confidential, and protected from unauthorized access. It encompasses the right to control and manage one's personal data, communications and online presence. Privacy in cloud computing refers to the protection and control of personal and sensitive data stored, processed, and transmitted through cloud services. It is important for users to assess the privacy practices and capabilities of cloud service providers. Some key aspects to consider regarding privacy are: **data confidentiality, data ownership and control, transparency and auditing, data breach response, regulatory compliance** etc.

---

## # Differences between Public Cloud and Private Cloud *[Imp]*

| Feature | Private Cloud | Public Cloud |
|---|---|---|
| Ownership | Owned and operated by a single organization | Owned and operated by a cloud service provider |
| Infrastructure | Dedicated hardware and resources | Shared hardware and resources |
| Customization | Highly customizable to specific requirements | Limited customization options as per provider's offerings |
| Accessibility | Accessible within the organization's network or via VPN | Accessible via the internet from anywhere |
| Cost | Higher upfront and maintenance costs | Pay-as-you-go model, cost based on usage |
| Security | Higher level of control and security | Relies on the security measures provided by the cloud service provider |

---

## # Cloud Computing Reference Model (Cloud Computing General Architecture)

```
┌──────────────┐ ┌──────────────────────────────────────────────────┐ ┌──────────────────┐
│Cloud Consumer│ │                  Cloud Provider                  │ │   Cloud Broker   │
├──────────────┤ │ ┌──────────────────┐ ┌───────────────┐ ┌──┐ ┌──┐ │ │ ┌──────────────┐ │
│ Cloud Auditor│ │ │ Service Layer    │ │ Cloud Service │ │S │ │P │ │ │ │   Service    │ │
│ ┌──────────┐ │ │ │  SaaS/PaaS/IaaS  │ │  Management   │ │e │ │r │ │ │ │Intermediation│ │
│ │ Security │ │ │ ├──────────────────┤ │ • Business    │ │c │ │i │ │ │ ├──────────────┤ │
│ │  Audit   │ │ │ │Resource Abstrac- │ │   Support     │ │u │ │v │ │ │ │   Service    │ │
│ ├──────────┤ │ │ │tion & Control    │ │ • Configura-  │ │r │ │a │ │ │ │ Aggregation  │ │
│ │ Privacy  │ │ │ ├──────────────────┤ │   tion        │ │i │ │c │ │ │ ├──────────────┤ │
│ │ Impact A.│ │ │ │Physical Resource │ │ • Portability │ │t │ │y │ │ │ │   Service    │ │
│ ├──────────┤ │ │ │Layer (Hardware,  │ │               │ │y │ │  │ │ │ │  Arbitrage   │ │
│ │Perf.Audit│ │ │ │ Facility)        │ │               │ │  │ │  │ │ │ └──────────────┘ │
│ └──────────┘ │ │ └──────────────────┘ └───────────────┘ └──┘ └──┘ │ │                  │
└──────────────┘ └──────────────────────────────────────────────────┘ └──────────────────┘
┌──────────────────────────────────────────────────────────────────────────────────────┐
│                                    Cloud Carrier                                     │
└──────────────────────────────────────────────────────────────────────────────────────┘
```
*Fig: Cloud Computing Reference Model (Architecture).*

The cloud computing reference model is a general high-level architecture and is meant to aid understanding of the cloud computing needs, usage, features, and standards.

The above architecture is an overview of the **NIST cloud computing reference architecture**, which outlines the primary actors and their cloud computing activities and roles. The NIST cloud computing reference architecture identifies **five primary players**:

1. **Cloud Consumer:** A cloud consumer is a person or organization who has a commercial connection with a cloud provider and consumes its services. A cloud consumer browses and uses a cloud provider's service and makes payment appropriately.
2. **Cloud Provider:** A cloud provider is a person or an organization that is responsible for making a service available to interested parties. A cloud provider deploys, configures, maintains, and upgrades the cloud software and infrastructures.
3. **Cloud Auditor:** A cloud auditor is a party who can do analysis of cloud service controls to provide an opinion on them. Audits are carried out to ensure that standards are met in terms of security measures, performance, privacy etc.
4. **Cloud Broker:** A cloud broker is a company that handles the usage, performance, and delivery of cloud services and negotiates contracts between cloud providers and cloud users.
5. **Cloud Carrier:** A cloud carrier operates as a middleman between cloud users and cloud providers, providing connectivity and transfer of cloud services.

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2081) that maps to Unit 2: Cloud Computing Architecture._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★×12 **What is SOA? Why and how are cloud applications designed with SOA (loosely coupled components)?** — _asked 13×: 2080 B, 2081 B, 2082 B, 2081 (old), 2078 (old), 2076 (old), 2075 (old), 2074 (old), 2073 (old), 2072 (old), 2071 (old), 2071-II (old), 2069 (old)_
    - [2080 Section B] Explain the role of SOA while developing cloud applications.
    - [2081 Section B [5]] How and why cloud applications are designed using loosely coupled components?
    - [2082 Section B [1+4]] What is SOA? Discuss why adoption of SOA is good while developing cloud applications.
    - [2081 (old) [6]] What do you mean by service oriented architecture? Explain with example.
    - [2078 (old) [2+4]] Define service-oriented architecture. Why is it defined as a black box and loosely coupled architecture?
    - [2076 (old) [3+3]] What is service oriented architecture? Mention its role in building cloud systems.
    - [2075 (old) [6]] Define SOA. How cloud services can be benefited by using the concepts of Service Oriented Architecture?
    - [2074 (old) [3+3]] Why cloud services are designed based on the loosely coupled component principle of Service Oriented Architecture? How SOA is used in designing cloud services?
    - [2073 (old) [2+4]] What do you mean by Service Oriented Architecture? How can you characterize Service Oriented Architecture?
    - [2072 (old) [6]] Explain the service oriented architecture (SOA) and its characteristics.
    - [2071 (old) [6]] Discuss about the planning needed for building the Service Oriented Architecture.
    - [2071-II (old) [2+4]] What do you mean by Service Oriented Architecture (SOA)? How cloud services get benefited by SOA?
    - [2069 (old) [6]] What do you mean by service oriented architecture (SOA)? Explain with example.
- ★★★★ **Describe the services / capabilities and characteristics of Platform-as-a-Service.** — _asked 5×: 2079 B, 2075 (old), 2073 (old), 2072 (old), 2069 (old)_
    - [2079 Section B [5]] Describe the services provided under Platform-as-a-service?
    - [2075 (old) [1+5]] What computing services are provided under PaaS? Discuss, with example, the concepts of perimeterized and deperimeterized dimensions in Jericho Cube Model.
    - [2073 (old) [3+3]] Discuss the capabilities that the cloud users can get through Platform-as-a-Service (PaaS). Also mention the key characteristics of PaaS.
    - [2072 (old) [6]] Explain the platform as a service (PaaS) and its characteristics.
    - [2069 (old) [6]] Explain the platform as a service and its challenges.
- ★★★★ **Explain Software-as-a-Service: its characteristics, benefits and implementation issues.** — _asked 5×: 2081 (old), 2075 (old), 2072 (old), 2071-II (old), 2069 (old)_
    - [2081 (old) [6]] Discuss about software as a service and its characteristics.
    - [2075 (old) [2+4]] Mention the characteristics of Software-as-a-Service (SaaS). What implementation issues should be considered in SaaS?
    - [2072 (old) [6]] Explain the software as a service and its characteristics.
    - [2071-II (old) [2+4]] What are the benefits of using Software-as-a-Service (SaaS) Model? Briefly discuss about the maturity levels of SaaS architecture.
    - [2069 (old) [6]] What are the implementation issues on SaaS? Explain.
- ★★★ **Define cloud services. Describe IaaS, PaaS and SaaS with examples (differentiate them).** — _asked 4×: 2080 A, 2081 A, Model Set A, 2078 (old)_
    - [2080 Section A] What is cloud computing? Describe cloud service models? _(also Unit 1)_
    - [2081 Section A [2+8]] Define cloud computing service. Describe each of PaaS, SaaS and IaaS with suitable examples. _(also Unit 1)_
    - [Model Set Section A] Describe the services provided under cloud computing. What are the benefits of virtualization? _(also Unit 3)_
    - [2078 (old) [6]] Differentiate platform as a service, infrastructure as a service and software as a service with each other.
- ★ **Differentiate public cloud from private cloud.** — _asked 2×: Model Set B, 2069 (old)_
    - [Model Set Section B] Differentiate public cloud from private cloud.
    - [2069 (old) [6]] What are the differences between public clouds and private clouds?
- ★ **Discuss the services provided under Infrastructure-as-a-Service (IaaS).** — _asked 2×: 2074 (old), 2071 (old)_
    - [2074 (old) [6]] Discuss the various services provided under Infrastructure-as-a-Service (IaaS).
    - [2071 (old) [6]] Describe the possible services that can be achieved through Infrastructure-as-a-Service (IaaS).
- **Differentiate infrastructure as a service from platform as a service with examples.** — _asked 1×: 2082 B_
- **Explain the components of cloud computing.** — _asked 1×: 2072 (old)_

### Cross-references (main topic is another unit, but this unit is involved)

- ★×5 **Define cloud / cloud computing and discuss the cloud deployment models (types of cloud) with their usages.** — _asked 6×: 2079 A, 2082 A, 2081 (old), 2073 (old), 2071-II (old), 2069 (old)_
    - [2079 Section A [2+8]] Define cloud computing. Discuss various cloud deployment models. _(also Unit 1)_
    - [2082 Section A [2+6+4]] What is cloud? Discuss different types of clouds with their usages? What are the cloud service requirements? _(also Unit 1)_
    - [2081 (old) [6]] Explain about cloud computing deployment models and compare them. _(also Unit 1)_
    - [2073 (old) [6]] What type of deployment models can be adopted in cloud computing? Describe each of them with suitable example. _(also Unit 1)_
    - [2071-II (old) [6]] Differentiate between each of private, public and hybrid cloud models with suitable examples. _(also Unit 1)_
    - [2069 (old) [6]] Explain the cloud deployment models. _(also Unit 1)_
- ★★ **When should hybrid (and community) cloud be adopted? How does hybrid differ from public and private cloud?** — _asked 3×: 2081 B, 2076 (old), 2075 (old)_
    - [2081 Section B [5]] When do organizations have to adapt hybrid and community cloud deployment models? _(also Unit 1)_
    - [2076 (old) [2+4]] What is the need for adapting hybrid cloud deployment model? How this model differs from public and private deployment models? _(also Unit 1)_
    - [2075 (old) [1+3+2]] How cloud services can be deployed? In which scenario hybrid cloud model is better to deploy? How it can be used in cloud? _(also Unit 1)_

<!-- past-questions-auto-section -->
