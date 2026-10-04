# UNIT-5: Advanced Database Models, Systems, and Applications

> *Syllabus: 8 Hrs.* · Source: `pdf notes/ADBMS-Unit-5.pdf` (6 pages)

---

## # Active Database Concepts and Triggers *[Imp]*

Active Database is a database system that goes beyond the traditional role of data storage and retrival by incorporating **active behaviour**. It enables the database to react and respond to events and triggers in real-time. Active databases are suitable for applications that require dynamic, event-driven behaviour and complex data processing.

A **trigger** is a procedure that automatically invokes DBMS in response to changes to the database, and is specified by the database administrator (DBA). A database with set of associated triggers is generally called **active database**. Triggers provide a powerful mechanism for automating actions and maintaining data consistency and integrity within the database.

### Active Database Example
Consider a banking system that uses an active database to monitor customer transactions and detect potential fraud activities. The database would be designed to react to certain triggers, such as high-value transaction or a series of unusual transactions from same or different locations within a short period. Here's how it could work:
1. **Trigger:** A high-value transaction occurs, exceeding a predefined threshold.
2. **Active Rule:** The active database has a rule defined to detect high-value transactions and potential fraud.
3. **Action:** The rule triggers an action, such as sending an alert to the bank's fraud detection team.
4. **Real-time Response:** Upon receiving the alert, the fraud detection team can take immediate action, such as blocking the account or contacting the customer to verify the transaction's legitimacy.

### ⊛ Differences between row-level and statement-level active rules/triggers
*(Side note, Nepali: if asked as "active rules" OR "triggers", write this same answer.)*

| Aspect | Row Level Active Rules | Statement Level Active Rules |
|---|---|---|
| **Scope** | Apply to individual rows within a table. | Apply to entire statements or transactions. |
| **Event Trigger** | Triggered by changes or events that affect specific rows. | Triggered by specific SQL statements or database operations. |
| **Rule Evaluation** | Evaluated for each affected row individually. | Evaluated once for the entire statement or transaction. |
| **Actions** | Actions can be performed on the affected row(s) individually. | Actions can affect multiple rows or entire result set. |
| **Performance** | Rule evaluation for each row can impact performance. | Rule evaluation is typically faster since it's done once. |

### ⊛ Applications/Uses of Active database
- Production control, e.g. power plants.
- Maintenance tasks, e.g. inventory control.
- Financial applications, e.g. stock trading.
- Telecommunication and network management.
- Air traffic control.
- Medical and Financial Decision Support Systems.

### ⊛ Weaknesses of active database
- Insufficient methodological support in design and analysis.
- Lack of standardization.
- Missing development and administration tools for triggers.
- Weak performance.
- Lack of support for application development in many active database management system prototypes.

---

## # Temporal Database Concepts *[Imp]*

A Temporal Database is a database with **built-in support for handling time sensitive data**. Usually, databases store information only about current state, and not about past states. For example in an employee database if the salary of a particular person changes, the database gets updated, the old value is no longer there. However, in many cases it is important to maintain past data. In these cases temporal databases are useful. Temporal databases store information about states of the real world across time. It stores information relating to **past, present and future** time of all events.

**Examples:**
1. **Finance:** stock price histories need to be maintained.
2. **Reservation Systems:** Date and time of all reservations are important.
3. **Personnel management:** salary and position history need to be maintained.
4. **Banking:** credit, debit, loan etc. histories need to be maintained.

### Types of time available in temporal database

#### 1) Valid time
Valid time is a time period during which a **fact is true in the real world**. For example, in a company the Salary of the employees have a valid start time and end time.

*E.g. Valid Time Table*

| Employee_no | Name | Salary | Valid Start Time | Valid End Time |
|---|---|---|---|---|
| E1 | Rajesh | 12000 | 2079-03-28 | 2080-06-28 |
| E2 | Dinesh | 15000 | 2079-02-20 | 2080-03-20 |
| E3 | Dinesh | 20000 | 2080-03-21 | 2080-06-21 |

#### 2) Transaction time
The time period during which a **fact stored in database was known**. Unlike valid time here we can rollback database.

*E.g. Transaction Time Table*

| Employee_no | Name | Salary | Transaction Start Time | Transaction End Time |
|---|---|---|---|---|
| E1 | Rajesh | 12000 | 2079-03-28, 10:02:33 | 2080-06-28, 10:02:33 |
| E2 | Dinesh | 15000 | 2079-02-20, 11:13:30 | 2080-03-20, 11:13:30 |

#### 3) Bi-temporal time *(OR Bi-temporal relation or database)*
Bi-temporal time **combines both valid and transaction time**. It stores data w.r.t both of valid time and transaction time. In some applications both dimension are needed and this comes in use.

*E.g. Bi-temporal Time Table*

| Employee_No | Name | Salary | Transaction Time | Valid Start Time | Valid End Time |
|---|---|---|---|---|---|
| E1 | Rajesh | 20,000 | 2078-10-20, 10:02:13 | 2075-10-10 | 2078-10-10 |
| E2 | Dinesh | 25,000 | 2079-12-13, 11:00:05 | 2078-12-15 | Now |
| E3 | Shyam | 18,000 | 2080-11-11, 08:25:10 | 2076-01-01 | 2078-12-05 |

---

## # Spatial Database Concepts

A spatial database is a database that is enhanced to **store and access spatial data** or data that defines a geometric shape. These data are often associated with geographic locations and features, or constructed features like cities. Data on spatial databases are stored as **coordinates, points, lines, polygons and topology**. Some spatial databases handle more complex data like three-dimensional objects.

Spatial databases address many of the limitations of static data files. Spatial databases can contain large amounts of data in multiple tables with linking mechanisms that maintain data integrity. They can enforce restrictions on data entry to limit collection of inconsistent data. They can grow, and can maintain copies of themselves for redundancy.

- **Examples of non-spatial data:** Names, phone numbers, emails etc.
- **Examples of spatial data:** Weather and climate data, Rivers, Farms, Medical imaging etc.

---

## # Multimedia Database Concepts *[Imp]*

Multimedia database is the **collection of interrelated multimedia data** that includes text, graphics, images, animations, video etc. Multimedia databases provide features that allow users to store and query different types of multimedia information. We can locate multimedia sources that contain certain objects of interest. For example, one may want to locate all video clips in a video database that include a certain person, say Roshan.

### ⊛ Contents of multimedia database
1. **Media data:** It is actual data which represents an object.
2. **Media format data:** The information such as resolution, sampling rate, encoding system, etc.
3. **Media keyword data:** Media keyword data are the keyword description related to the generation of data. Examples are: place, time, date of recording etc.
4. **Media Feature data:** Media feature data contains data which is content dependent such as kind of texture, different shapes present in data etc.

### ⊛ Challenges to multimedia databases
1. **Design:** physical, conceptual, and logical design not addressed entirely.
2. **Storage:** stored on standard disc, can lead to problems like representation, compression etc.
3. **Performance:** low performance since multimedia databases consume a lot of processing power and bandwidth.
4. **Queries and Retrival:** Multimedia data lead to retrival and query issues such as efficient query formation, query execution etc. problems.

### ⊛ Multimedia Database Applications
- Documents and record management.
- Knowledge dissemination.
- Education and training.
- Marketing.
- Advertisement.
- Entertainment.

---

## # Deductive Database Concepts

A database system that can **make deductions based on rules and facts** stored in the database. **Datalog** is the language typically used to specify facts, rules, and queries in deductive databases.

> **Database + Inference = Deductive Database**

It uses two main types of specifications: **"Facts" and "Rules"**. Facts are specified in a manner similar to the way relations are specified, except that it is not necessary to include attribute name. Rules are somewhat similar to relational views. They specify **virtual relations**.

**Example:**
```
                James
               /     \
          Franklin   Jenny
           /    \        \
       Rajesh  Roshan   Dinesh
```

| Facts | Rules |
|---|---|
| Supervise(Franklin, Rajesh). | Superior(X, Y) ← Supervise(X, Y). |
| Supervise(Franklin, Roshan). | Superior(X, Y) ← Supervise(X, Z), Superior(Z, Y). |
| Supervise(James, Franklin). | Subordinary(X, Y) ← Superior(Y, X). |
| Supervise(James, Jenny). | |
| Supervise(Jenny, Dinesh). | |

*(The handwritten note writes "Subordinary"; the standard textbook name is `Subordinate`.)*

---

## # Introduction to Information Retrival (IR) and Web Search *[Imp]*

| Information Retrival (IR) | Data Retrival |
|---|---|
| The software that deals with the organization, storage, retrival and evaluation of information from document repositories particularly textual information is called information retrival. | Data retrival deals with obtaining data from a database management system such as ODBMS. It is the process of identifying and retriving the data from the database, based on the query provided by user or application. |
| Retrives information about a subject. | Determines the keywords in the user query and retrives the data. |
| Not always well structured and is semantically ambiguous. | Has well defined structure and semantics. |
| The results obtained are approximate matches. | The results obtained are exact matches. |
| Results are ordered by relevance. | Results are unordered by relevance. |
| It is a probabilistic model. | It is deterministic model. |

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2077) that maps to Unit 5: Advanced Database Models, Systems, and Applications._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★×9 **What is an active database? What are triggers? Explain with an example / uses.** — _asked 10×: 2080 B, 2081 B, 2079 B, 2082 A, 2077 (old), 2076 (old), 2073 (old), 2072 (old), 2070 (old), 2069 (old)_
    - [2080 Section B [2.5+2.5]] What is the concept of active database? What are triggers?
    - [2081 Group B [2+3]] What are triggers? What are the uses of triggers?
    - [2079 Section B [2+3]] What is spatial database? Explain the concept of trigger with an example.
    - [2082 Section A [2+3+5]] How do spatial databases differ from regular databases? What are deductive databases? How do you apply trigger in active database? Illustrate with an example.
    - [2077 (old) [2+4]] What is active database? Discuss generalized model for active databases.
    - [2076 (old) [2+4]] What are the uses of active database? Discuss active database with example.
    - [2073 (old)] Define active database. Discuss some applications of active databases.
    - [2072 (old)] Explain the following terms: Active database
    - [2070 (old)] Discuss some applications of active database. How do spatial databases differ from regular database?
    - [2069 (old)] Explain the following terms: ECA model
- ★×7 **Why do we need temporal databases? Explain valid time, transaction time and bi-temporal.** — _asked 8×: Model Set B, 2077 (old), 2076 (old), 2074 (old), 2073 (old), 2072 (old), 2071 (old), 2070 (old)_
    - [Model Set Section B] Why do we need temporal database? Explain different time dimensions in this database.
    - [2077 (old) [3+3]] Discuss how time is represented in temporal databases and compare the different time dimensions.
    - [2076 (old) [2+4]] Why do we need temporal database? Discuss valid time, transaction time, and bi-temporal relations.
    - [2074 (old)] What is temporal database? Explain the terms date, time, timestamp, interval and period.
    - [2073 (old)] What are the differences between valid time, transaction time, and bi-temporal relations?
    - [2072 (old)] Discuss how time is represented in temporal database and compare different time dimensions.
    - [2071 (old)] Discuss how time is represented in temporal databases and compare the different time dimensions.
    - [2070 (old)] Explain the following terms: Temporal database
    - [2072 (old)] Explain the following terms: Calendars
- ★★★★ **What is a multimedia database? Its contents, challenges and applications.** — _asked 5×: Model Set B, 2075 (old), 2074 (old), 2072 (old), 2070 (old)_
    - [Model Set Section B] Explain multimedia database in brief. What are the different applications of multimedia database?
    - [2075 (old) [1+2+3]] Define multimedia database. Discuss benefits of multimedia databases. How do you query image database?
    - [2074 (old)] What is multimedia database? What are the nature of multimedia database and applications?
    - [2072 (old)] Describe multimedia database. What are the different types of multimedia data that are available in current systems?
    - [2070 (old)] Enumerate the limitations of conventional database compared to multimedia database.
- ★★★ **What is a spatial database? Why do we need it / how does it differ from regular databases?** — _asked 4×: 2081 B, 2069 (old), 2075 (old), 2074 (old)_
    - [2081 Group B [2+3]] Why do we need spatial databases? What are common types of analysis for spatial data?
    - [2069 (old)] Explain the following terms: Spatial database
    - [2075 (old) [1+5]] Define GIS. Discuss different data modeling and representation for GIS data.
    - [2074 (old)] What is GIS? What are GIS data operations?
    - [2069 (old)] Explain the following terms: GIS
- ★ **What is a deductive database? (short note)** — _asked 2×: 2076 (old), 2071 (old)_
    - [2076 (old)] Write short notes on: Deductive database
    - [2071 (old)] Explain the following terms: Knowledge base

### Cross-references (main topic is another unit, but this unit is involved)

- **Write short notes on a. CAP Theorem b. Deductive database** — _asked 1×: 2079 B_ _(also Unit 4)_
- **Write short notes on: a) Big data b) Information retrieval** — _asked 1×: 2080 B_ _(also Unit 4)_
- **Write short notes on: a) Map Reduce b) Multimedia database** — _asked 1×: 2081 B_ _(also Unit 4)_

<!-- past-questions-auto-section -->
