# UNIT-3: Cloud Virtualization Technology

> *Syllabus: 10 Hrs.* · Source: `pdf notes/CC-Unit-3.pdf` (11 pages, handwritten pages 14–24)

---

## # Introduction to Virtualization *[Concept Imp]*

Virtualization in cloud computing refers to the technique of **creating virtual versions or representations of various computing resources**, such as servers, storage devices, networks and operating systems. It involves abstracting the physical infrastructure and dividing it into multiple virtual environments that can be used independently by different users or applications.

The virtualization process utilizes specialized software called **hypervisors or virtual machine monitors (VMMs)** to create and manage virtual machines (VMs). These virtualized entities operate as self-contained units, complete with their own operating systems and applications, while sharing the underlying physical resources.

```
 ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐
   ┌─────────────┐     ┌─────────────┐
 │ │ Application │ ... │ Application │ │
   ├─────────────┤     ├─────────────┤
 │ │     OS      │     │     OS      │ │
   ├─────────────┤     ├─────────────┤
 │ │     VM      │     │     VM      │ │
   └─────────────┘     └─────────────┘
 │ ┌───────────────────────────────┐ │
   │          Hypervisor           │
 │ └───────────────────────────────┘ │
   ┌───────────────────────────────┐
 │ │           Hardware            │ │
   └───────────────────────────────┘
 └ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘
```
*Fig: Concept of Virtualization.*

*Side notes:* "The term **provisioned** used in VM below refers to the act of allocating or providing resources." · "These **VMM, VM, Container** are the components of virtualization."

- **Hypervisor or VMM:** It is responsible for managing the virtualized infrastructure. The hypervisor runs on the physical server and enables the creation, allocation, and monitoring of multiple VMs or containers.
- **Virtual Machines (VMs):** These are the virtualized instances of servers, operating systems, and applications. Each VM runs independently, and can be provisioned, migrated, and scaled as needed.
- **Containers:** Containers are lightweight and isolated virtual environments that share the host operating system's kernel.

---

## # Types of Virtualization *[Imp]*  ⟵ OR Server and Machine Virtualization

### 1. Server Virtualization
It involves dividing a physical server into multiple virtual machines (VMs), each running its own operating system and applications. This enables efficient utilization of server resources and allows multiple users or applications to share the same physical server.
**Example:** VMware vSphere, Microsoft Hyper-V.
**Advantages:**
- → Higher server ability
- → Cheaper operating costs
- → Eliminate server complexity
- → Increased application performance

### 2. Storage Virtualization
Storage virtualization is an array of servers that are managed by a virtual storage system. The servers aren't aware of exactly where their data is stored and instead function more like **worker bees in a hive**. It enables the centralization and management of storage devices, simplifies data management, and allows for features such as data replication and snapshotting.
**Example:** EMC ViPR, OpenStack Cinder.
**Advantages:**
- → Centralized management of storage resources
- → Simplified administration
- → Increased storage efficiency
- → Improved data availability and disaster recovery

### 3. Network Virtualization
Network virtualization refers to the management and monitoring of an **entire computer network as a single administrative entity**. Network virtualization allows the creation of virtual networks that can be allocated, managed and configured independently. It provides flexibility, scalability, and isolation for different applications sharing the same physical network.
**Example:** VMware NSX, Cisco ACI.
**Advantages:**
- → Enhanced flexibility, scalability and isolation
- → Simplified network management

### 4. Desktop Virtualization
Desktop virtualization involves delivering desktop environments to end-users from a centralized server. The user's desktop environment is virtualized and runs on a server, and the user accesses it remotely using thin clients or other devices. Desktop virtualization provides flexibility, security, and simplified management of desktop environments.
**Example:** VMware Horizon, Citrix Virtual Apps and Desktops.
**Advantages:**
- → Centralized management and delivery of desktop environments
- → Reduced administration efforts
- → Enhanced security
- → Access to desktop environments from various devices

### 5. Application Virtualization
This type of virtualization abstracts applications from the underlying operating system and encapsulates them into self-contained units. These units, known as virtualized applications or containers, can run on different operating systems or platforms without the need for installation or conflicts with other applications.
**Example:** Docker, Kubernetes.
**Advantages:**
- → Simplified application deployment
- → Increased portability and compatibility
- → Efficient utilization of resources

### 6. Data Virtualization
It involves creating a **unified view of data from multiple sources**, such as databases, files, or web services, without physically moving or copying the data. Data virtualization provides a layer of abstraction that allows applications to access and manipulate data from different sources as if it were in a single location.
**Example:** Denodo, Oracle Data Virtualization.
**Advantages:**
- → Unified view of data from various sources
- → Easy data integration and access
- → Reduced data duplication and redundancy
- → Real-time data access and analysis

---

## ⊛ Types of Server and Machine Virtualization

1. **Full-Virtualization:** In full-virtualization, a hypervisor is installed on the physical server. The hypervisor allows multiple virtual machines (VMs) to run on the server independently, each with its own operating system (OS) and applications.
2. **Para-Virtualization:** In para-virtualization, the guest operating systems are **modified to be aware that they are running in a virtualized environment**. The guest operating systems communicate with the hypervisor, enabling optimized interactions and resource management.
3. **Hardware-assisted Virtualization:** Hardware-assisted virtualization utilizes specific hardware features, such as **Intel VT-x or AMD-V**, to improve virtualization performance and security.
4. **Container-based Virtualization:** It enables the creation and execution of lightweight, isolated containers that share the host OS kernel. Containers provide an efficient and portable way to package and deploy applications.

## ⊛ Types of Storage Virtualization

1. **Block-Level Storage Virtualization:** It operates at the block level of the storage system, abstracting the physical storage devices and presenting them as logical storage volumes or blocks. It allows for aggregation and management of multiple storage devices, regardless of their manufacturers.
2. **File-Level Storage Virtualization:** It abstracts the underlying physical storage systems and presents them as logical file systems. It enables the integration and centralized management of file-based storage resources, allowing access and movement of files across different storage devices.

---

## # Implementation Levels of Virtualization Structures

There are **5 implementation levels** of virtualization structures:

```
┌──────────────────────────────────────┐
│ Application Level                    │
│   [ JVM / .NET CLR ]                 │
├──────────────────────────────────────┤
│ Library Level                        │
│   [ WINE / vCUDA ]                   │
├──────────────────────────────────────┤
│ Operating System Level               │
│   [ Virtual Environment / FVM ]      │
├──────────────────────────────────────┤
│ Hardware Abstraction Level           │
│   [ VMware / Virtual PC ]            │
├──────────────────────────────────────┤
│ Instruction Set Architecture Level   │
│   [ BIRD / Dynamo ]                  │
└──────────────────────────────────────┘
```
*Fig: Levels of virtualization.* *(The notes write "JVM" as "JUM".)*

1. **Instruction Set Architecture Level (ISA):** In this level, virtualization in ISA is accomplished by **ISA emulation**. This is useful for running large amounts of legacy code that was originally developed for various hardware configurations. These programs can be executed on the virtual machine through an ISA. The fundamental emulation requires the use of an **interpreter**. This translator translates the source code and turns it into a hardware-readable format for processing.
2. **Hardware Abstraction Level (HAL):** Hardware-level virtualization occurs **directly on top of the hardware**. This method creates a virtual hardware environment for a virtual machine as well as handles the underlying hardware through virtualization. The goal is to virtualize the resources of a computer, such as its processors, memory and I/O devices.
3. **Operating System Level:** The virtualization at operating system level establishes an **abstract layer between the programs and the OS**. It functions as a separate container on the actual server and operating system, utilizing hardware and software. To allocate hardware resources, OS-level virtualization is often utilized in the creation of virtual environments. Every user gets their virtual environment with their virtual hardware resources.
4. **Library Support Level:** Instead of the OS's long system calls, most programs use **APIs revealed by user-level libraries**, as most systems have well-documented APIs. Virtualization using library interfaces is achieved by using **API hooks** to regulate the communication channel between programs and the rest of the system. This concept has been applied by the software utility **WINE to support Windows programs on top of UNIX hosts**.
5. **Application Level:** In application level, the entire environment of the platform does not need to be virtualized. As applications run as a single process on a computer's operating system, this can also be referred to as **process-level virtualization**. The most popular approach is to deploy **high level language (HLL) VMs**.

---

## # Benefits / Advantages of Virtualization *[Imp]*  ⟵ also answer for "Why virtualization is perfect for cloud computing?"

- ↳ **It is cheaper:** because it does not need the usage or installation of physical hardware components. No need to allocate a significant amount of storage; we just buy a license and access it.
- ↳ **It keeps costs predictable:** as virtualization is provided by a third party and cost is almost fixed.
- ↳ **It reduces workload:** immediate updates to hardware and software are maintained by service providers. This allows individuals to focus on their work, reducing workload.
- ↳ **It offers better uptime:** most service providers guarantee 99.99% uptime.
- ↳ It allows for faster deployment of resources.
- ↳ Faster backup and disaster recovery.
- ↳ It provides energy savings.
- ↳ More efficient IT operations.

## # Disadvantages of Virtualization

- ↳ It can have a high cost of implementation.
- ↳ It creates security risk.
- ↳ It creates an availability issue: what if assets are unavailable?
- ↳ It creates a scalability issue.
- ↳ It takes more time than that of a local system.

---

## # Virtualization Software

Virtualization software refers to the technology that enables the **creation and management of virtual instances or virtual machines (VMs)** on physical hardware infrastructure. It allows for efficient utilization of computing resources by abstracting the underlying hardware and providing a virtual environment for running multiple operating systems and applications.

Virtualization software allows a single host computer to create and run one or more virtual environments. It is most often used to emulate a complete computer system in order to allow a guest OS to be run. **E.g.** Linux to run as guest on top of a Windows PC.

---

## # Types of Hypervisor (or VMM types) *[Imp]*

A hypervisor, also known as **virtual machine monitor (VMM)**, is computer hardware platform virtualization software that allows several OSs to share a single hardware host. Each OS appears to have the host's processor, memory and resources to itself. The hypervisor is controlling the host processor and resources, distributing what is needed to each OS and ensuring that the guest OSs do not disrupt each other.

The hypervisor is responsible for managing virtualized infrastructure. The hypervisor runs on the physical server and enables the creation, allocation, and monitoring of multiple VMs or containers. There are two types of hypervisors:
1. **Type 1 hypervisor** (native, bare metal, or embedded hypervisor).
2. **Type 2 hypervisor** (hosted hypervisor).

### Type 1 Hypervisor
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ Operating    │ │ Operating    │ │ Operating    │
│ System       │ │ System       │ │ System       │
│ [Application]│ │ [Application]│ │ [Application]│
└──────────────┘ └──────────────┘ └──────────────┘
┌────────────────────────────────────────────────┐
│                   Hypervisor                   │
└────────────────────────────────────────────────┘
┌────────────────────────────────────────────────┐
│                 Host Hardware                  │
└────────────────────────────────────────────────┘
```
*Fig: Type 1 Hypervisor.*

Type 1 hypervisors are those that **operate directly on system hardware**. They are frequently referred to as "native", "bare metal", or "embedded" hypervisors. On top of this layer we can install many virtual machines. The machines are not connected in any way and can have different instances of OS and act as different application servers. It is **highly secure**. **Example:** Oracle VM, Microsoft Hyper-V etc.

### Type 2 Hypervisor
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ Operating    │ │ Operating    │ │ Operating    │
│ System       │ │ System       │ │ System       │
│ [Application]│ │ [Application]│ │ [Application]│
└──────────────┘ └──────────────┘ └──────────────┘
┌────────────────────────────────────────────────┐
│                   Hypervisor                   │
└────────────────────────────────────────────────┘
┌────────────────────────────────────────────────┐
│                Operating System                │
└────────────────────────────────────────────────┘
┌────────────────────────────────────────────────┐
│                 Host Hardware                  │
└────────────────────────────────────────────────┘
```
*Fig: Type 2 Hypervisor.*

Type 2 hypervisor is **installed on top of an existing OS**. It allows users to utilize their personal computer OS as a host for VMs. Type 2 hypervisors are primarily used on client systems where efficiency is not as important, or on systems where support for a wide range of I/O devices is required. This is **less secure than Type 1** hypervisor. **Example:** VMware Server, Microsoft Virtual PC etc.

---

## # Load Balancing *[Imp]*

Load balancing refers to the process of **distributing a set of tasks over a set of resources** with the aim of making their overall processing more efficient. Load balancing can optimize the response time and avoid unevenly overloading some compute nodes while other nodes are left idle. It refers to distributing incoming network traffic across a group of backend servers.

```
  Client ⟷ ┐
  Client ⟷ ├──▶ [ Internet ] ⟷ [ Software Load Balancer ] ⟷ [ Application Servers ]
  Client ⟷ ┘
```
*Fig: Load Balancing.*

### Load balancer performs the following functions:
- → Distributes client requests or network load efficiently across multiple servers.
- → Ensures high availability and reliability by sending requests only to servers that are online.
- → Provides flexibility to add or subtract servers as demand requires.

### Benefits:
- → Reduced downtime
- → Scalable
- → Flexible
- → Efficient

---

## # Infrastructure Requirement for Virtualization

**Virtual infrastructure** is a collection of software-defined components that make up an enterprise IT environment. A virtual infrastructure provides the same IT capabilities as physical resources, but with software the IT team can allocate these virtual resources quickly and across multiple systems based on the varying needs of the enterprise.

Virtualization products have strict requirements on **backend infrastructure components including storage, backup, system management, security and time sync**. Ensuring these components requires critical configuration for successful implementation.

### Hardware Requirement:
| Component | Requirement |
|---|---|
| CPU | 4 or more cores |
| Memory | minimum 2 GB |
| Network | minimum one NIC, plus one for management interface |
| Storage | local storage (SATA/SAS), minimum 100 GB |

### For long-term value we need:
- **Plan ahead:** When designing a VI, the IT team should consider how business growth, market fluctuation, and advancement in technology might impact their hardware requirements, reliance on computer network and storage resources.
- **Look for ways to cut costs:** Cost-cutting initiatives may range from replacing old servers and renegotiating vendor agreements to automating time-consuming server management tasks.
- **Prepare for failure:** The IT team should prepare for the worst-case scenario by taking advantage of monitoring tools, purchasing extra hardware and relying on clusters to better manage host resources.

---

## ⊛ Differences between Full-Virtualization and Para-Virtualization *[Imp]*

| Full Virtualization | Para Virtualization |
|---|---|
| Virtual machine permits the execution of instructions with running of **unmodified OS** in an entirely isolated way. | Virtual machine does not implement full isolation of OS, rather provides a **different API** which is utilized when the OS is subjected to alteration. |
| Less secure | More secure |
| Slower | Faster |
| More portable and compatible | Less portable and compatible |
| Eg. Microsoft and Parallels systems | Eg. VMware and Xen |

## ⊛ Differences between Type 1 Hypervisor and Type 2 Hypervisor *[Imp]*

| Type 1 Hypervisor | Type 2 Hypervisor |
|---|---|
| A hypervisor that runs **directly on the host's hardware** to control the hardware and to manage guest OS. | A hypervisor that runs **on a conventional OS** just as other computer programs do. |
| Faster | Slower |
| High performance as there is no middle layer | Comparatively reduced performance |
| Better scalability | Not so much, because of its reliance on the underlying OS |
| Hardware virtualization | OS virtualization |
| Eg. Microsoft Hyper-V | Eg. VMware Workstation |

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2081) that maps to Unit 3: Cloud Virtualization Technology._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★★★ **What is the role of virtualization in cloud computing ("virtualization is the key to cloud")?** — _asked 5×: 2081 (old), 2078 (old), 2074 (old), 2073 (old), 2071 (old)_
    - [2081 (old) [6]] Explain the role of virtualization in cloud computing with practical example.
    - [2078 (old) [2+4]] What is virtualization? How are cloud services based on the concept of virtualization?
    - [2074 (old) [2+4]] What is para-virtualization? How virtualization is used to enforce cloud computing services?
    - [2073 (old) [2+4]] Define virtualization. What is the role of virtualization in cloud computing?
    - [2071 (old) [4+2]] "Virtualization is the key to cloud computing". Justify this statement with proper arguments. How hypervisors are used in cloud computing services?
- ★★★ **What is data center virtualization? Its need, benefits and building blocks.** — _asked 4×: 2076 (old), 2075 (old), 2071-II (old), 2069 (old)_
    - [2076 (old) [2+4]] What is data center virtualization? Discuss the building blocks of data centers.
    - [2075 (old) [2+4]] How data center virtualization is done? Discuss the various building blocks of data center.
    - [2071-II (old) [6]] What is the need of data center virtualization? What are the benefits of data center virtualization?
    - [2069 (old) [6]] Explain the data center virtualization.
- ★ **What is virtualization? Discuss the different types of virtualization.** — _asked 2×: 2079 A, 2081 B_
    - [2079 Section A [2+2+6]] What is virtualization? Why is virtualization perefect of cloud computing? Discuss different types of virtualization.
    - [2081 Section B [5]] Discuss the various types of virtualizations.
- ★ **What is load balancing? How is load balancing done?** — _asked 2×: 2079 B, 2080 B_
    - [2079 Section B [2+3]] What is load balancing? How is load balancing done?
    - [2080 Section B] What is load balancing? How is load balancing done?
- ★ **Discuss the implementation levels of virtualization structures (+ significance, benefits, infrastructure requirements).** — _asked 2×: 2080 A, 2082 A_
    - [2080 Section A] Discuss different implementation levels of virtualization. What are the benefits of virtualization?
    - [2082 Section A [2+5+3]] What is the significance of virtualization in cloud computing? Discuss the implementation levels of virtualization structures. What are the infrastructure requirements for virtualization?
- ★ **Explain the different types of hypervisors.** — _asked 2×: 2082 B, Model Set B_
    - [2082 Section B [5]] Explain different types of hypervisors.
    - [Model Set Section B] Discuss the different types of hypervisors.

### Cross-references (main topic is another unit, but this unit is involved)

- **Describe the services provided under cloud computing. What are the benefits of virtualization?** — _asked 1×: Model Set A_ _(also Unit 2)_

<!-- past-questions-auto-section -->
