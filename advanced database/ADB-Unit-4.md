# UNIT-4: Distributed Databases, NOSQL Systems, and BigData

> *Syllabus: 12 Hrs.* · Source: `pdf notes/ADBMS-Unit-4.pdf` (12 pages)

---

## # Distributed Database *[Imp]*

A distributed database refers to a database system that is **spread across multiple computers or nodes, connected by a computer network**. In this type of database, the data is stored in a distributed manner, with each node holding a subset of the overall data. The nodes can be located in the same physical location or geographically dispersed.

The primary goal of a distributed database is to provide **scalability, fault tolerence, and improved performance** compared to centralized database. A distributed database can handle larger data volumes and support higher levels of concurrent access.

In distributed database system, there are typically two main components:
1. **Data Distribution:** The data is partitioned and distributed across multiple nodes in the network. Different strategies can be used for data distribution, such as horizontal partitioning (where each node holds a portion of the rows of a table) or vertical partitioning (where each node holds a subset of columns for table).
2. **Data Replication:** To improve fault tolerence and availability, copies of data may be stored on multiple nodes, which is data replication. It ensures that if one node fails, the data can still be accessed from other nodes.

### ⊛ Advantages of distributed databases
1. Reflects organizational structure which are naturally distributed over several locations.
2. **Improved availability:** designed to continue even if there failure of one node occurs.
3. **Improved performance:** Data exists in more than one site so that each site handles only a part of entire database which improves performance.
4. **Modular growth:** New site can be added to hardware without affecting operations of other site.
5. **Integration:** We can integrate software component from different vendors to meet their specific requirements.

### ⊛ Disadvantages of distributed databases
1. **Complexity:** Distributed databases are much more complex than centralized databases.
2. **Cost:** Due to complex in nature, maintenance and other costs are higher.
3. Lack of Standards.
4. Lack of experience.
5. **Security:** Along with replicated data networks itself has to be also made secure.

---

## # Data Fragmentation *[Imp]*

Data fragmentation refers to the process of dividing a database's tables or relations into smaller, more managable pieces called **fragments**. These fragments are distributed across different nodes in the distributed database system.

The goal of data fragmentation is to improve performance and efficiency by distributing data across multiple nodes. It allows for parallelism and reduces the amount of data that needs to be transmitted over the network for query processing.

### ⊛ Data Fragmentation techniques with example

#### 1) Vertical Fragmentation
It involves dividing a table into **subsets of columns or attributes**. Each subset is stored on a different node. This fragmentation technique is useful when different subsets of attributes are frequently accessed together or when there is a need to reduce data transmission over the network.

*Example:* Suppose we have a "Product" table with the attributes: Product ID, Product Name, Category, Price, and Stock, as follows:

| Product ID | Product Name | Category | Price | Stock |
|---|---|---|---|---|

Now vertical fragmentation can be applied to this table, where Fragment 1 contains attributes related to identification and name of fragment, while Fragment 2 contains attributes related to category, price, and stock information.
- **Fragment 1:** Product ID, Product Name
- **Fragment 2:** Category, Price, Stock

#### 2) Horizontal Fragmentation
It involves dividing a table into **subsets of rows or tuples**. Each subset is stored on a different node. This fragmentation technique is useful when there is a need to distribute data evenly across nodes or when subsets of rows are frequently accessed together.

*Example:* Suppose we have an "Employee" table with attributes: Employee ID, Name, Department, Position, and Salary. Now, Horizontal fragmentation can be applied to this table based on specific ranges or conditions. For instance, we can fragment the table into two subsets as follows:
- **Fragment 1:** Employee ID from 1 to 100
- **Fragment 2:** Employee ID from 101 to 200

In this case, Fragment 1 contains the rows or tuples with Employee IDs ranging from 1 to 100 while, Fragment 2 contains the rows or tuples with Employee IDs ranging from 101 to 200.

#### 3) Hybrid Fragmentation
Hybrid fragmentation is a **combination of both vertical and horizontal** fragmentation techniques. It involves dividing a table into subsets of rows and columns, which are then distributed across different nodes. This fragmentation technique offers flexibility in optimizing query performance based on specific access patterns and requirements.

*Example:* Suppose we have a "Sales" table with attributes: Sale ID, Product ID, Customer ID, Sale Date, Quantity, and Total Amount.
Now, we can perform horizontal fragmentation based on range of Sale IDs:
- **Fragment 1:** Sale IDs from 1 to 500
- **Fragment 2:** Sale IDs from 501 to 1000

Similarly, we can perform vertical fragmentation based on the attributes:
- **Fragment 1:** Sale ID, Product ID, Customer ID
- **Fragment 2:** Sale Date, Quantity, Total Amount

---

## # Replication and Allocation Techniques for Distributed Database Design *[Imp]*

### ⊛ Data Replication
Data Replication is the process of **creating and maintaining multiple copies of same data across different nodes** in a distributed system. Each copy of the data is known as a **replica**. It is an important mechanism, because it enables organizations to provide users with access to current data where and when they need it. It is intended to increase the fault tolerence of a system such that if one database fails another can continue to serve queries or requests.

**Purpose**
- System availability
- Performance enhancement
- Scalability

**Challenges**
- Placement of replicas (where to put)
- Propagation of updates among replicas.
- Lack of consistency.

**Advantages**
- Reliability
- Quick response
- Simpler Transaction
- Reduction in network load.

**Disadvantages**
- Requires huge storage
- Increased cost.
- More complexity in data updating.

### ⊛ Data Allocation
Data allocation refers to the **placement of data and processing tasks across different nodes** in a distributed database system. It involves determining how to distribute data and workload to achieve optimal performance and resource utilization. The choice of sites and degree of replication depend on the performance and availability goals of the system and on the types and frequencies of transactions submitted at each sites.
There are four alternative strategies regarding placement of data which are as follows:
1. **Centralized:** Consists of single database, and DBMS stored at one site with user distributed across network.
2. **Fragmented:** Partitions the database into disjoint fragments, with each fragment assigned to one site.
3. **Complete Replication:** Consists of maintaining a complete copy of database at each site.
4. **Selective Replication:** Combination of Centralized, Fragmented, and Complete replication.

---

## # Types of Distributed Database Systems

### 1) Homogeneous Distributed Database System
In homogeneous distributed database system, all participating nodes use the **same DBMS software**. The data and schema are typically replicated across multiple nodes, and each node can process local transactions and queries. Homogeneous systems provide high availability, fault tolerence, and load balancing.

**Types:**
1. **Autonomous:** Each database is independent that functions on its own. They are integrated by a controlling application and use message to share updates.
2. **Non-autonomous:** Data is distributed across the homogenous node and a central DBMS coordinates data updates across sites.

### 2) Heterogenous Distributed Database System
In heterogeneous distributed database system, different nodes may use **different DBMS software or have varying data models**. These systems often require a middleware layer or data integration tools to facilitate communication and data exchange between different nodes. Heterogenous systems are useful when integrating existing databases from multiple sources or different data models.

**Types:**
1. **Federated:** Independent in nature and integrates together as single database.
2. **Unfederated:** Central coordinating module is used to access database.

---

## # Distributed Database Architectures

DDB/DDBS architecture are generally developed on three parameters:
1. **Distribution:** It states the physical distribution of data across different sites.
2. **Autonomy:** It indicates the distribution of control of dbms and degree to which each DBMS can operate independently.
3. **Heterogenity:** Refers to uniformity or dissimilarity of data model system components and databases.

### 1) General Architecture of Pure Distributed Databases
Here, we discuss both the logical and component architectural models of a DDBS. The figure below describes the generic schema architecture of a DDBS.

```
      User                              User
       ↕                                 ↕
  [External View]                  [External View]
            ↘                       ↙
         [ Global Conceptual Schema (GCS) ]
            ↙                       ↘
 [Local Conceptual Schema (LCS)] .... [Local Conceptual Schema (LCS)]
            ↕                                 ↕
 [Local Internal Schema (LIS)]  ....  [Local Internal Schema (LIS)]
            ↕                                 ↕
        (Stored data)    . . . . . . .    (Stored data)

        Fig: Schema architecture of distributed database
```

This architecture has four levels of schemas:
1. **External View or Schema (EV or ES):** Presents user view of data.
2. **Global Conceptual Schema (GCS):** Presents the global logical view of data, which provides network transparency.
3. **Local Conceptual Schema (LCS):** Presents logical data organization at each site.
4. **Local Internal Schema (LIS):** Presents physical data organization at each site.

### 2) Federated Database Schema Architecture

```
 [External Schema]   [External Schema]   . . . .   [External Schema]
          \               /                               |
        [Federated Schema]          . . . . .      [Federated Schema]
          /           \                                   |
 [Export Schema]   [Export Schema]   . . . .        [Export Schema]
          \           /                                   |
      [Component Schema]            . . . .       [Component Schema]
              |                                           |
        [Local Schema]              . . . . .        [Local Schema]
              |                                           |
       [Component DBS]              . . . . .       [Component DBS]

 Fig: The five-level schema architecture in a federated database system (FDBS).
```

1. **Local Schema:** Conceptual schema (full database definition).
2. **Component Schema:** Derived by translating local schema into common data model.
3. **Export Schema:** Represents the subset of a component schema.
4. **Federated Schema:** Global schema, which is the result of integrating all the shareable export schemas.
5. **External Schema:** define the schema for a user group or an application.

### 3) Three-Tier Client/Server Architecture

```
 ┌──────────────────────────────────────────────────┐
 │                     Client                       │
 │   User Interface or Presentation Tier (Layer)    │
 │            (Web browser, HTML, JS, ...)          │
 └──────────────────────────────────────────────────┘
                      ↕  HTTP Protocol
 ┌──────────────────────────────────────────────────┐
 │                Application Server                │
 │              Application Logic Tier              │
 │        (Application program, JAVA, C++, ...)     │
 └──────────────────────────────────────────────────┘
                      ↕  ODBC, JDBC, SQL/CLI
 ┌──────────────────────────────────────────────────┐
 │                 Database Server                  │
 │      Query and transaction processing tier       │
 │          (Database access, SQL, XML, ...)        │
 └──────────────────────────────────────────────────┘
          Fig: Three-tier client/server architecture
```

1. **Presentation Layer (Client):** Provides UI and interacts with user. Handles user inputs, outputs and navigations by accepting user commands and displays needed information in static or dynamic web pages.
2. **Application Layer (Business logic):** Programs the application logic. Additional functionalities are handeled here like: security, id verification, and other functions.
3. **Database Server:** Handles queries and updates requests from the application layer, processes the requests and sends back results.

---

## # Introduction to NOSQL Systems *[Imp]*

NOSQL Systems are alternative to traditional relational databases, empowering developers and organizations to efficiently handle large-scale data and build scalable, flexible, and high-performance applications.

A NOSQL database, which stands for **"non SQL" or "non-relational"** is a database that allows for data storage and retrival. It **avoids joins, and is easy to scale**. NoSQL is used for big data and real-time web apps.

**Why NoSQL?**
- Efficient method
- Can handle large-scale data
- Scalable and Flexible.
- High-Performance
- Effective for big data and real-time web apps.

### ⊛ RDBMS vs. NoSQL

| RDBMS | NoSQL |
|---|---|
| Old method and proper format of data. | New method and less properly formatted than RDBMS. |
| UI tools to access data are much more and easily available. | UI tools to access data are less and are not easily available. |
| Less scalable and flexible. | More scalable and flexible. |
| Effective when data is less and almost fixed. | Effective for huge data and real-time web apps. |
| Multiple tables can be joined easily in RDBMS. | Multiple tables can not be joined in NoSQL. |
| Documents cannot be stored due to structured format. | Documents can be stored due to unstructured format. |
| *Example:* Oracle, MySQL, SQL Server etc. | *Example:* IBM Domino, Oracle NoSQL, Apache HBase etc. |

---

## # Types of NoSQL Databases *[Imp]*

### 1) Document-based
Document-based NoSQL Databases store and retrive data in a **semi-structured format known as documents**. Each document represents a single entity and can be stored in various formats such as JSON, BSON, XML etc. Each document has a set of field and value pairs. The values might be of any type such as text, images, Boolean, arrays etc. Document based databases are suitable for unstructured or rapidly evolving data. Following are the examples of document-based NoSQL databases:
1. **MongoDB:** It is a widely used document database known for its flexibility and scalability. It stores data in BSON (Binary JSON) format.
2. **Couchbase:** Couchbase is a NoSQL database that combines key-value and document store concepts.
3. **Apache CouchDB:** CouchDB is an open-source document database that stores data in JSON format.

### 2) Key-Value Stores
It is a type of NoSQL database that store data as a **collection of key-value pairs**. In this model, each piece of data is associated with a unique key, and the database retrives or updates the value based on these keys. Key-value Stores are known for their simplicity, high scalability, and fast data access. Following are some examples of key-value store databases:
1. **Redis:** Redis is an in-memory key-value store known for its high performance and versatility.
2. **Riak:** Riak is a distributed key-value store designed for high availability and fault tolerence.
3. **DynamoDB:** DynamoDB is a fully managed key-value store service provided by Amazon Web Services (AWS).

### 3) Column-based or Column-family stores
These databases store and organize data **by column rather than by row**. In this data model, data is grouped and stored together based on the columns it belongs to, which allows for efficient storage and retrival of specific columns or subsets of columns. Column-based databases are particularly well-suited for handling large amounts of structured data and analytical workloads. Following are some examples of column-based databases:
1. **ClickHouse:** ClickHouse is an open-source columnar database, optimized for online analytical processing (OLAP).
2. **Apache Druid:** Druid is a distributed, column-based database designed for real-time analytics.
3. **Vertica:** Vertica is designed for high-performance analytics at scale.

### 4) Graph-based
These NoSQL databases use **graph structures** to represent and store data. In graph-based database, data is modeled as **vertices (nodes) and edges** for relationships. This allows for efficient representation and querying of highly interconnected data. Following are some examples of graph databases:
1. **Amazon Neptune:** Amazon Neptune is fully managed graph database service provided by Amazon Web Services (AWS).
2. **JanusGraph:** JanusGraph is an open-source, distributed graph database built on Apache HBase for storage.
3. **OrientDB:** OrientDB is a multi-model graph database that also supports document and key-value models.

---

## # The CAP Theorem *[Imp]*

CAP Theorem is a theoretical framework which stands for **Consistency, Availability, and Partitioning**. CAP theorem helps to understand the limitation of NoSQL systems. NoSQL can't provide all three Consistency, Availability, and Partitioning together. CAP states that we can only achieve **at most two out of three** guarentees of database: consistency, availability, and partition tolerence.

```
                C
               / \
    AC system /   \ CP system
             /     \
            A ----- P
             AP system
```

- **Consistency:** Every nodes of database has exactly same information at given time.
- **Availability:** Ability of database to be always available no matter what happens.
- **Partitioning:** Having ability to support broken links within the cluster in database in which it is distributed.

⇒ In pratical terms, this theorem has led to the classification of distributed systems into following three categories:
- **CP Systems:** These systems prioritize consistency and partition tolerence over availability. They ensure that all nodes have consistent data but may sacrifice availability during network partitions. *Example:* Apache Cassandra.
- **AP Systems:** These systems prioritize availibility and partition tolerence over consistency. They provide high availability and partition tolerance but may allow for temporary inconsistencies in data. *Examples:* Amazon DynamoDB, Riak.
- **CA Systems:** These systems prioritize consistency and availability but sacrifice partition tolerance. They operate as a single centralized system and do not tolerate network partitions. *Example:* traditional database running in single data center.

> *Transcriber's note: Apache Cassandra is usually classed as an **AP** system (tunable consistency). Common CP examples are HBase, MongoDB (default config), and Redis Cluster/ZooKeeper-style stores. Mention HBase/MongoDB for CP in the exam to be safe.*

---

> *[Big Data, MapReduce, Hadoop — all three topics **Imp** for short note.]*

## # BigData

Big data refers to **large and complex sets of data** that are difficult to process and analyze using traditional methods. It is characterized by its **volume, variety, and velocity**. The volume refers to the massive amount of data generated, variety refers to the diverse types and formats of data, velocity signifies the high speed at which data is generated.

Big data offers immense value as it provides organizations with insights, patterns, and trends that were previously challenging to uncover. By analyzing large and diverse datasets, organizations can make data-driven decisions, optimize processes, detect anomalies and gain a competitive advantage. To process and analyze big data, specialized tools and technologies have emerged, such as Hadoop, Apache Spark, and NoSQL databases.

## # MapReduce

MapReduce is a programming model and a computational algorithm used for processing and analyzing large volumes of data in a distributed computing environment. It was developed by **Google** to address the challenges of processing big data efficiently across multiple machines in a cluster.

The MapReduce model divides a complex computational task into two main phases: the **map phase** and the **reduce phase**. Map phase divides the input data into smaller portions and processes independently in multiple nodes, with each node applying map function and generating intermediate key-value pairs. In reduce phase, the key-value pairs are sorted and processed by reduce function. The reduce function performs a specific computation on these pairs and generates the final output.

## # Hadoop

Hadoop is an **open-source framework** that provides a distributed computing environment for storing and processing large volumes of data. It was created by **Apache Software Foundation** and is designed to handle big data challenges.

Hadoop consists of two core components: **Hadoop Distributed File System (HDFS)** and **MapReduce**. HDFS allows data storage and handle large datasets by dividing them into smaller blocks. MapReduce enables parallel processing by dividing data into chunks, processes them, and combines the results.

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2077) that maps to Unit 4: Distributed Databases, NoSQL Systems, and Big Data._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★★★ **What is a distributed database? Benefits over a centralized database.** — _asked 5×: 2079 A, 2080 A, 2075 (old), 2071 (old), 2069 (old)_
    - [2079 Section A [1+3+6]] Define distributed database. What are the benefits of using distributed databases over centralized database? Explain availability, reliability, and scalability features of distributed databases.
    - [2080 Section A [3+2+5]] Why distributed database is important? What is transparency? Explain different types of transparencies in distributed databases.
    - [2075 (old) [3+3]] What are the benefits of using distributed databases? Discuss different types of distributed database systems.
    - [2071 (old)] Describe the main reasons for the potential advantage for distributed database. What additional functions does it have over centralized DBMS?
    - [2069 (old)] Discuss the relative advantages of centralized and distributed database.
- ★★★ **What is data fragmentation? Explain horizontal and vertical fragmentation with example.** — _asked 4×: 2079 B, 2080 B, Model Set A, 2076 (old)_
    - [2079 Section B [1+4]] Why fragmentation is carried out? Difference between horizontal and vertical fragmentation.
    - [2080 Section B [1+4]] Define fragmentation. Explain horizontal fragmentation with an example.
    - [Model Set Section A] What is distributed database? Explain data fragmentation techniques in detail with suitable example.
    - [2076 (old) [1+5]] What is data fragmentation? Discuss horizontal and vertical fragmentation in detail.
- ★★ **Why is NoSQL essential? Explain the features / characteristics of NoSQL systems.** — _asked 3×: 2079 B, 2080 B, 2082 B_
    - [2079 Section B [2+3]] Why NOSQL system is essential? What are the different characteristics of this system?
    - [2080 Section B [5]] What are the characteristics of NOSQL Systems?
    - [2082 Section B [5]] Explain the features of NOSQL system.
- ★★ **State / explain the CAP theorem.** — _asked 3×: 2081 B, 2082 B, 2079 B_
    - [2081 Group B [5]] What is the CAP theorem? Explain.
    - [2082 Section B [2.5+2.5]] State CAP theorem. What is meant by cost based query optimization? _(also Unit 3)_
    - [2079 Section B [2×2.5]] Write short notes on a. CAP Theorem b. Deductive database _(also Unit 5)_
- ★★ **Discuss replication and allocation techniques for distributed database design.** — _asked 3×: 2082 B, Model Set B, 2074 (old)_
    - [2082 Section B [5]] Discuss the replication and allocation techniques for distributed database design.
    - [Model Set Section B] Explain different techniques for distributed database design.
    - [2074 (old)] Explain the following terms: Data replication
- ★ **What is Big Data? What are its 3 V's? (short note)** — _asked 2×: 2081 B, 2080 B_
    - [2081 Group B [1.5+3.5]] What is Big Data? What are its 3 V's?
    - [2080 Section B [2×2.5]] Write short notes on: a) Big data b) Information retrieval _(also Unit 5)_
- ★ **Types of transparency in distributed databases (+ distributed DB architecture).** — _asked 2×: 2082 A, 2071 (old)_
    - [2082 Section A [3+7]] List the types of transparency in distributed database. Explain the distributed database architecture.
    - [2071 (old)] Explain the following terms: Distribution Transparency
- **Explain different distributed database architectures. What is data fragmentation?** — _asked 1×: 2081 A_
- **Write short notes on: a) Map Reduce b) Multimedia database** — _asked 1×: 2081 B_ _(also Unit 5)_
- **Explain document-based NOSQL system with example.** — _asked 1×: Model Set B_
- **Explain the following terms: Distributed transaction** — _asked 1×: 2071 (old)_
- **Explain the following terms: Degree of homogeneity of DBMS** — _asked 1×: 2070 (old)_

### Cross-references (main topic is another unit, but this unit is involved)

- **Write short notes on: a) Indexing b) MapReduce** — _asked 1×: Model Set B_ _(also Unit 1)_

<!-- past-questions-auto-section -->
