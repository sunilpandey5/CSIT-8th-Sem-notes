# UNIT-6: Cloud Platforms and Applications

> *Syllabus: 12 Hrs.* · Source: `pdf notes/CC-Unit-6.pdf` (10 pages, handwritten pages 37–46)

---

## # Web Services  ⟵ OR Web Server

Web service refers to the **software system designed to support interoperable machine-to-machine interaction over the computer network and World Wide Web (WWW)**. A server running on the network listens for requests at a certain port and serves web content such as HTML, JSON, XML etc. Web services are client-server applications that interact using HTTP over the WWW.

```
                    ┌────────────────┐
              Find  │ Service Broker │  Publish
            ┌──────▶│                │◀──────┐
            │       └────────────────┘       │
   ┌────────┴───────┐                ┌───────┴─────────┐
   │Service Consumer│◀── Interact ──▶│Service Providers│ (Services)
   └────────────────┘                └─────────────────┘
       (Client)
```
*Fig: Web Services Model.*

A key aspect of web services is that applications developed in different languages connect by transferring data over a web service between clients and servers. A client invokes a web service by submitting an **XML request**, and the service responds with an **XML response**. A web service must perform the following functions:
- → Accessible through the Internet or intranet networks.
- → An XML communication protocol that is standardized.
- → Self-description using the standard XML language.
- → Discoverable through a simple location method.

### Characteristics:
- → Web services are XML-based.
- → Web service is loosely coupled.
- → Web service can be synchronous or asynchronous.
- → Web service supports Remote Procedure Calls (RPCs).
- → Web service supports document exchange.

### Benefits / Advantages:
- → Reduces development time.
- → Simpler infrastructure, which helps to realize greater ROI.
- → Web services provide **interoperability**, i.e., applications developed in one programming language can communicate with applications developed in other programming languages.
- → Web services interact via regular Internet technology.
- → It allows effective technology distribution over a complete network in a B2B business where both parties understand how the process works.

### Types of Web Services:
XML-RPC, UDDI, SOAP, REST are some important types of web services.

#### 1. XML-RPC
XML-RPC (Remote Procedure Call) is the most fundamental XML protocol for exchanging data across a wide range of network devices, which allows applications to invoke functions or procedures across a network.

XML-RPC performs RPCs using XML messages. In the XML request, the XML-RPC client gives a procedure name and arguments, and the server delivers either a fault or a response in the XML response. This platform-independent web service uses HTTP to transmit data and communicate other information from the client to the server in a timely and efficient manner.

```
 ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐
 [Data] ─code─┐                      ┌─code─▶ [Data]
 [Data] ─code─┼─▶ (XML) ── HTTP ──▶ (XML) ─code─▶ [Data]
 [Data] ─code─┘                      └─code─▶ [Data]
 └ ─ ─ ─ ─ ─ ─ ─ ─ ─ [ XML-RPC ] ─ ─ ─ ─ ─ ─ ─ ─ ┘
```
*Fig: XML-RPC.*

#### 2. UDDI
**Universal Description, Discovery, and Integration (UDDI)** is an XML-based standard used to **describe, publish, and discover web services**. UDDI is a platform-independent and open framework. It serves as an online register for firms across the world. The major purpose is to improve the efficiency of digital transactions and e-commerce across enterprise platforms. UDDI communicates via SOAP, CORBA, and the Java RMI protocol. UDDI uses **WSDL** to describe web service interfaces.

*Transcriber note: the notes write "Description, Discription" and "COBRA"; the correct names are Description, **Discovery**, and **CORBA**.*

```
                 ┌──────┐
  Search Service │ UDDI │ Register Service Contents
        ┌───────▶│      │◀────────┐
        │        └──────┘         │
     (User) ◀──── Internet ────▶ (Service Provider)
```
*Fig: UDDI.*

#### 3. SOAP
SOAP stands for **Simple Object Access Protocol**. It is a **W3C standard, XML-based web service protocol** for exchanging structured data and documents through HTTP or SMTP. As it is language independent, it enables separate programs running on different platforms to communicate using XML. It is a platform-independent format for sending messages. SOAP also uses the web service description model using **WSDL (Web Services Description Language)** documents.

```
              SOAP Request Message ✉
   (SOAP Sender) ──── HTTP ────────────▶ (SOAP Receiver)
   (SOAP Sender) ◀─────────── HTTP ──── (SOAP Receiver)
              SOAP Response Message ✉
```
*Fig: Basics of SOAP communication.*

#### 4. REST
REST (**Representational State Transfer**) is an architectural paradigm in which **each unique URL represents a distinct object** of some type. REST allows communication and connections between devices and the Internet for API-based operations. A REST web service communicates through HTTP and supports various HTTP methods, including **GET, POST, PUT, and DELETE**. It also provides basic **CRUD** functions.

```
 (Service Requester) ── HTTP ──▶ [GET/POST/PUT/DELETE] ──▶ (Service Provider)
         ▲                                                        │
         └──────────────────────── [Response] ◀───────────────────┘
```
*Fig: RESTful Web Service Model (Request & Response).*

### # SOAP vs. REST *[Imp]*

| SOAP | REST |
|---|---|
| It stands for Simple Object Access Protocol. | It stands for Representational State Transfer. |
| It is an XML-based messaging protocol. | It is not a protocol. It is an architectural style for distributed hypermedia systems. |
| It needs more bandwidth and resources for better web performance. | REST requires less bandwidth and resources as compared to SOAP. |
| It does not have great performance as compared to REST. | It has better performance as compared to SOAP. |
| It does not support error handling. | It has built-in error handling. |
| SOAP is a heavyweight XML protocol. | REST is lightweight, scalable, and maintainable. |
| It cannot be cached. | It can be cached. |

---

## # AppEngine *[Imp]*

AppEngine, also called **Google App Engine (GAE)**, is a cloud computing **platform as a service (PaaS)** that allows us to create and run web apps on Google-managed data centers. App Engine provides **automatic scaling** for web applications, which means that when the number of requests for an application rises, App Engine automatically assigns more resources to the web application to accommodate the increased demand. App Engine helps to build highly scalable applications and generally supports apps written in **Go, PHP, Java, Python, Node.js, .NET, and Ruby**. The service is **free up to a particular number of consumed resources**. The most impressive feature of GAE is its capacity to handle built-in apps in Google's data centers.

```
                         [ Application ]
                ┌───────────────┴───────────────┐
           [ Service ]                     [ Service ]
          ┌─────┴─────┐                   ┌─────┴─────┐
     [Version]    [Version]          [Version]    [Version]
      ┌───┴────┐                          ┌───┴────┐
 [Instance] [Instance]            [Instance]   [Instance]
```
*Fig: The App Engine architecture in cloud computing.*

### Services Provided by App Engine:
- → PaaS to build and deploy scalable applications.
- → Hosting facility in fully managed data centers.
- → A fully managed, scalable environment or platform.
- → Support in the form of popular development languages and developer tools.

### Features of App Engine:
- → Supports a wide range of programming languages.
- → Fully managed and scalable.
- → Pay-per-use.
- → Reliable diagnostic services to help to identify and resolve bugs.
- → **Traffic segmentation**, which automatically routes incoming traffic to different versions of the apps.

### Benefits / Advantages:
- → High availability.
- → User-friendly platform.
- → Wide range of APIs.
- → Enhanced scalability.
- → Pricing intelligence.
- → Increased savings.

---

## # Azure Platform *[Imp]*

**Microsoft Azure Platform (MAP)**, originally known as **Windows Azure**, is a public cloud computing platform developed by Microsoft. It provides solutions such as Infrastructure as a Service (IaaS), Platform as a Service (PaaS), and Software as a Service (SaaS). These services can be used for analytics, virtual computing, storage, networking and much more. Users can select among these services to create and grow new applications, as well as run existing apps on the public cloud.

### What is Microsoft Azure used for?
Running virtual machines or containers in the cloud is one of Microsoft Azure's most common uses. Azure is also extensively utilized as a platform for cloud-based database hosting. This platform is also commonly used for disaster recovery and backup.

### Azure products and services:
1. **Compute:** Allows users to deploy and manage VMs, containers, and batch tasks.
2. **Mobile:** Aids developers in the creation of cloud apps for mobile.
3. **Web:** Aids in the creation and deployment of web apps.
4. **Storage:** Offers scalable cloud storage for organized (structured) and unstructured data.
5. **Analytics:** Real-time analytics like ML, IoT, data warehousing etc.
6. **Networking:** Comprises virtual network, traffic management etc.
7. **Identity:** Guarantees that only authorized users can access services.
8. **IoT:** Assists customers in collecting, monitoring, and analyzing IoT data from sensors and other devices.

---

## # Aneka *[Imp]*  ⟵ OR Aneka Container

Aneka is a **cloud-based platform and framework for constructing distributed applications, developed by Manjrasoft**. Aneka serves as an **Application Platform as a Service** for cloud computing. Aneka provides a variety of programming paradigms such as **Task Programming, Thread Programming, and MapReduce Programming**. It also provides tools for quick application development and smooth deployment on private or public clouds to distribute applications.

Aneka makes use of the **idle CPU cycles of a heterogeneous network of desktop PCs, servers, and data centers**. Aneka provides a comprehensive set of APIs for developers. Aneka technology primarily consists of two key components:
- → **SDK (Software Development Kit)** containing application programming interfaces (APIs) and tools essential for rapid development of applications.
- → A **Runtime Engine and Platform** for managing deployment and execution of applications on private or public clouds.

### Types of services hosted in Aneka container:
1. **Web applications:** Aneka containers can host web applications built with different technologies such as Java, .NET, PHP, Python and more. These containers provide a runtime environment for executing web applications and handling HTTP requests.
2. **Microservices:** Aneka supports the deployment of microservices, which are small, independent, and loosely coupled services that work together to form larger applications.
3. **Database services:** Aneka containers can host databases, allowing for efficient data storage and retrieval.
4. **Content Management Systems (CMS):** Aneka containers can host content management systems like WordPress, Drupal, or Joomla.

*Transcriber note: the textbook (Buyya, *Mastering Cloud Computing*, ch. 5) describes the services hosted in an Aneka container as three layers — **Fabric services**, **Foundation services** and **Application services**. 2081 Group A asks exactly this; the chapter artifact covers it.*

---

## # Open Challenges of Cloud

1. **Security and Privacy:** Customers need to trust that their data is protected from unauthorized access, data breaches, and other security threats. Cloud providers must implement robust security measures, encryption tools, privacy policies etc. to ensure the confidentiality and integrity of customer data. Security remains a significant concern in the cloud.
2. **Data Governance and Compliance:** Cloud computing involves storing and processing vast amounts of data. Ensuring compliance with data protection regulations can be challenging.
3. **Performance and Reliability:** Cloud services need to deliver consistent performance and reliability to meet the demands of users and applications. Issues like latency and network congestion can impact performance and reliability.
4. **Cost Management and Optimization:** Managing cloud costs can be complex. Organizations need to optimize resource allocation, monitor usage, and choose appropriate pricing models to avoid unexpected expenses.
5. **Data Transfer and Bandwidth Limitations:** Transferring large volumes of data to and from the cloud can be time-consuming and costly, especially when dealing with limited bandwidth or data transfer fees.

---

## # Applications of Cloud Computing *[Imp]*

### 1. Scientific Applications

1. **Healthcare: ECG analysis in Cloud:** In the healthcare field, cloud applications are being used to support scientists in developing preventive solutions for diseases.
   The **ECG machine measures the electrical activity of the heart's cardium** and, as a result, a waveform of the heartbeat is created. Here, cloud computing technology allows the **remote monitoring of patient heartbeat data**, and the patient at risk can be constantly monitored without going to hospital for ECG analysis. Also, doctors will be instantly notified of cases that need their attention.
2. **Biology: Protein Structure Prediction (PSP):** A protein is made up of peptide bonds that connect lengthy sequences of amino acids. Proteins' primary structures are created first, then secondary, tertiary & quaternary from the fundamental structure.
   Protein structure predictions are made in this manner and it employs a variety of technologies including neural networks, AI, ML, bioinformatics and many more.
   The use of cloud computing in PSP is because **PSP requires high computing capabilities and extensive I/O operations**. Structure prediction is a computationally tough task, and the cloud also helps in making 3D model structures much faster than manually.
3. **Geo Science: Satellite Image Processing:** Massive volumes of geographic and non-spatial data are collected, produced, and analyzed by geoscience applications. To process this large volume of data, more advanced technology is needed.
   The fundamental component of geoscience is **GIS**, and all sorts of spatially linked data may be captured, stored, manipulated, analyzed, managed, and presented using GIS applications. Cloud computing offers the necessary infrastructure to support these types of applications and several technologies are integrated into it.
   That huge amount of data (in TBs) should be stored in the cloud because it is difficult to do so in physical storage devices, which are less reliable, expensive, and difficult to manage.

### 2. Business and Consumer Applications

1. **CRM and ERP:** CRM (customer relationship management) and ERP (enterprise resource planning) systems are two industry categories that are booming in the cloud. **Cloud CRM** programs provide small businesses and start-ups a terrific way to get fully working CRM software with small expenditures and monthly fees.
   **Cloud-based ERP** systems are less mature, and they must compete with well-established in-house solutions. Their purpose is to give a unified perspective and access to all activities required to keep a complicated company running.
2. **Social Networking:** In the previous several years, social networking programs have evolved to become the most popular websites on the Internet. **Twitter and Facebook** have used cloud computing technology to maintain their traffic and smoothly serve millions of users. For social networks that are continually growing their user base, the cloud has the ability to expand while systems are operating; this is the most appealing aspect. With this feature of the cloud, social networks can start with low cloud resources in their initial phase and can increase resources as the number of users goes on increasing. This helps in cost management as well as efficient use of resources.

---

## ⊛ What is a bucket in Amazon Simple Storage Service? How is addressing of a bucket done? *[Model set question, Q.No. 9]* *[Imp]*

**Ans:** In Amazon Simple Storage Service (S3), a **bucket is a container for storing objects (files) in the cloud**. It acts as the top-level folder or directory within S3, and we can think of it as a logical unit where we can store our data. **Each bucket has a globally unique name**, which means that no two buckets in S3 can have the same name.

To address or access a bucket in Amazon S3, we need to use its unique bucket name in the URL. The general format for addressing a bucket is:

  `http://<bucket-name>.s3.amazonaws.com`

For example, if we have a bucket named "my-bucket", we would address it as:

  `http://my-bucket.s3.amazonaws.com`

We can also use the **AWS Management Console, AWS SDKs (Software Development Kits), or AWS CLI (Command Line Interface)** to interact with S3 buckets, perform operations like creating, deleting, or modifying buckets, and upload or retrieve objects from the bucket.

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2081) that maps to Unit 6: Cloud Platforms and Applications._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★ **Explain the services of the Azure platform (storage services, Azure shell, monitoring).** — _asked 3×: 2079 B, 2080 B, 2082 B_
    - [2079 Section B [5]] Explain the various services provided under Azure platform?
    - [2080 Section B] Explain the storage services provided by Windows Azure.
    - [2082 Section B [1+4]] What is azure shell? Explain about azure monitoring services.
- ★★ **Amazon Web Services / Amazon EC2 and its features.** — _asked 3×: 2080 B, 2076 (old), 2072 (old)_
    - [2080 Section B] Describe Amazon EC2 and its features.
    - [2076 (old)] Write short notes on: Amazon Web Services
    - [2072 (old) [6]] Explain the service provided by the Amazon EC2 service from user perspective.
- ★★ **How are cloud platforms used in business and consumer applications?** — _asked 3×: 2082 B, Model Set B, 2080 B_
    - [2082 Section B [5]] How are cloud platforms used in business and consumer applications?
    - [Model Set Section B] Describe how cloud computing is used in business and consumer applications.
    - [2080 Section B] Mention how business and scientific applications can be benefited from cloud computing.
- ★★ **Aneka: architecture, the Aneka container and the services hosted in it.** — _asked 3×: 2081 A, 2082 B, Model Set B_
    - [2081 Section A [5+5]] Describe the architecture of Aneka. Discuss how application services, foundation services, and fabric services are organized in Aneka.
    - [2082 Section B [1+4]] What is Aneka container? Explain the components of Aneka Framework.
    - [Model Set Section B] Describe the types of services hosted in Aneka container.
- ★ **What is a bucket in Amazon S3? How is a bucket created / addressed?** — _asked 2×: 2079 B, Model Set B_
    - [2079 Section B [3+2]] What is bucket in Amazon Web Service (AWS). How bucket is created?
    - [Model Set Section B] What is a bucket in Amazon Simple Storage Service (S3)? How is addressing of a bucket done?
- ★ **Google App Engine: how developers use it, and its core components.** — _asked 2×: 2079 B, 2080 B_
    - [2079 Section B [5]] How developers can use Google AppEngine for development and hosting services?
    - [2080 Section B] Discuss the core components of AppEngine.
- ★ **Describe the scientific applications of cloud computing (e.g. remote ECG monitoring).** — _asked 2×: 2079 B, 2081 B_
    - [2079 Section B [5]] Describe how cloud computing technology can be applied to support remote ECG monitoring as part of scientific application?
    - [2081 Section B [5]] Describe the various scientific applications of cloud computing.

<!-- past-questions-auto-section -->
