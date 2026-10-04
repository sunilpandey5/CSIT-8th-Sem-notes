# UNIT-2: Object and Object Relational Databases

> *Syllabus: 10 Hrs.* · Source: `pdf notes/ADBMS-Unit-2.pdf` (9 pages)

---

## # Object Database Concepts *[Imp]*

Object-oriented database (OODB) are databases that represent data in the form of **objects and classes**. In object-oriented terminology, an object is a real-world entity and a class is a collection of objects.

> **Object-oriented programming + Relational database feature = Object-oriented database model.**

The main goal of OODB is to combine the advantages of object-oriented technologies and traditional databases. It helps improving the modeling of real-world concepts in the database.

### ⊛ Characteristics [Features]
- It keeps up a direct relation between real world and database objects.
- It provides system generated **object identifier** for each objects.
- OODBS are **extensible**, which identifies new datatypes and operations to be performed on them.
- Provides **encapsulation**.
- Provides **inheritance**.
- **Overloading, Overriding and Late Binding.**

### ⊛ OODBMS Advantages
- Enhanced modeling capabilities: since data are more closer to real world.
- Capable of handling a large variety of data types such as pictures, audio, video etc.
- Support for long-duration transaction because there will not be any expiration in the session.
- Improved performance.
- More expressive Query language.

### ⊛ OODBMS Disadvantages
- Lack of universal data model because there is no universally agreed data model.
- Not easy for less experienced end-users.
- Lack of standard.
- Lack of support for security.
- Implementation is complex.

---

## # Object Database Extensions to SQL *[Imp]*

SQL is a standard language for RDBMS. In **SQL3** features of object-oriented databases were incorporated into SQL standards. Following are some of object database features that have been included in SQL.

1. **Type constructor** have been added. Basically two types of constructor:
   - Row type → tuple (or struct) constructor.
   - Collection type → set, list, and bag constructor.
2. Mechanism of specifying **object identifier** through one of reference type is included.
3. **Encapsulation** of operation is provided through mechanism of **user-defined types**.
4. **Inheritance** mechanisms are provided using keyword **UNDER**.

---

## # The ODMG Object Model

ODMG stands for **Object Data Management Group**. It is a data model upon which the Object definition language (ODL) and Object query language (OQL) are based. It is meant to provide a standard data model for object database.

ODMG is made up of parts, some of which are as follows:
- the object model.
- object definition language (ODL).
- object query language (OQL).
- binding to object-oriented programming language.

### ODMG Characteristics
- Easy to link with programming language.
- No need for user defined keys.
- Easy modeling.
- Can store non-textual data.

### Advantages
1. **Speed:** Access to data can be faster because an object can be retrived directly.
2. **Improved performance:** best for object oriented programming.
3. **Extensibility:** any kinds of data structure are used to hold data.
4. Capable of handling variety of data.
5. Avoids the **impedance mismatch**.

### ⊛ Differentiate objects and literals in ODMG

| Objects | Literals |
|---|---|
| Objects have both object identifier and state (current data). | Literals has a value (state) but no object identifier. |
| Values can be modified. | Constant value. |
| Object may be transient or persistant. | Literals may be atomic, structure, and collection. |

---

## # Object Definition Language (ODL)

Object Definition Language (ODL) is a language used in the context of object-oriented databases to define the structure and characteristics of objects within a database. In ODL, data is organized and stored as objects rather than in traditional relational tables. Some common elements found in an ODL include: **Classes, Attributes, Relationships, Inheritance, Methods, Constraints.**

ODL provides a powerful and expressive language for defining object-oriented database schemas. It enables the modeling and organization of data in a way that closely aligns
 with the principles of object-oriented programming, offering flexibility, modularity, and extensibility in database design.

**Class Declarations:**
```
interface <name> { elements = attributes, relationships, methods }
```

**Element Declarations:**
```
attributes (<type> : <name>);
relationships (<rangetype> : <name>);
```

**Example:**
```
Type Date Tuple (Year, day, month)
Type Year, day, month integer

interface Manager {
    keys id;
    attribute String name;
    attribute String phone;
    relationship set<Employee> employees inverse Employee::manager;
}

interface Employee {
    keys id;
    attribute String name;
    attribute Date Start_Date;
    relationship Manager manager inverse Manager::employees;
}
```
*(The handwritten example writes the inverse as `Manager::employee`; the two inverse names should match each other.)*

---

## # Object Database Conceptual Design

Object database conceptual design is the first stage in the object database design process. The goal at this stage is to design a database that is **independent of database software and physical details**. The conceptual design has four steps, which are as follows:

### 1) Data Analysis and Requirements
The first step in conceptual design is to discover the characteristics of the data elements for information.
- **Information needs:** What kind of information is needed?
- **Information users:** Who will use the information?
- **Information sources:** Where is the information to be found?
- **Information constitution:** What data elements are needed to produce the information?

### 2) Entity Relationship Modeling and Normalization
For ER model, the designer must communicate and enforce appropriate standards to be used in the documentation of design.
- Identify, analyze, and refine business rules.
- Identify the main entities.
- Define relationships among entities.
- Define attributes, primary keys, and foreign keys for each of the entities.
- Normalize the entities.
- Complete the initial ER diagram.
- Validate ER model.
- Modify ER model.

### 3) Data Model Verification
In this step, ER model must be verified against the proposed system. Verification requires that the model be run through a series of tests against:
- End-user data views.
- All required transactions: SELECT, INSERT, UPDATE, and DELETE operations.
- Access rights and security.
- Business-imposed data requirements and constraints.

### 4) Distributed Database Design
Although not a requirement for most databases, sometimes a database may need to be distributed among multiple geographically disperse locations. If the database data and processes are to be distributed across the system, portions of a database, known as **database fragments**, may reside in several physical locations.

*(PDF note: pages 5 and 6 of ADBMS-Unit-2.pdf are the same page scanned twice.)*

---

## # Object Query Language (OQL) *[Imp]*

Object Query Language (OQL) is an **SQL like declarative language** that provides a rich environment for efficient querying of database objects, including high-level primitives for object sets and structures.

The OQL syntax for queries is similar to the syntax of relational Standard Query Language (SQL), with additional features of ODMG concepts such as object identity, complex objects,
 operations, inheritance, polymorphism and relationships. It is designed to work closely with programming languages for which an ODMG binding is defined such as C++, Java etc.

**Example:** Query to retrive the names of all departments in the college of 'Engineering' can be written as follows:
```sql
SELECT D.Dname
FROM   D in Departments
WHERE  D.College = 'Engineering';
```
Here, `Departments` is **entry point** which refers to a persistent collection of objects. Whenever a collection is referenced in an OQL query we should define a **iterator variable** `D`, that ranges over each object in collection.

⇒ A query does not have to follow SELECT…FROM…WHERE structure in the simplest case:
- `Q1: DEPARTMENTS;` — returns reference to the collection of all persistent DEPARTMENTS objects whose type is `set<DEPARTMENT>`.
- `Q2: CS_DEPARTMENT;` — returns reference to the individual object of type DEPARTMENT.

⇒ Names or attribute names are connected using **dot notation**:
- `Q3: CS_DEPARTMENT.Chair`
- `Q3A: CS_DEPARTMENT.Chair.Rank`
- `Q3B: CS_DEPARTMENT.Has_faculty`

---

## # Language Binding in the ODMG Standard

Language binding in the ODMG standard enables the integration of programming languages with ODMG-compliant databases, enabling developers to work with objects using their preferred programming language through a standardized interface.
In the ODMG standard, language bindings are defined for several programming languages such as **C++, Java, and Smalltalk**.

1. **C++ Language Binding:** The ODMG C++ language binding provides language transparent extensions that provide facilities for object creation, naming, manipulation, deletion, transactions, and database operations. The C++ binding allows persistence capable classes created by inheritance.
2. **JAVA Language Binding:** This binding uses established Java language practice and style to be natural to the Java environment and programmers. It adds classes and other constructs to the Java environment to support the ODMG object model including collections, transactions and databases without altering the semantics of the language.
3. **Smalltalk Language Binding:** It provides ability to store, retrive and modify persistent objects in smalltalk. The binding includes a mechanism to invoke OQL and procedures for transactions and operations on databases. This binding directly maps all the classes, relationships, transactions, and database operations to standard collection classes and methods.

### ⊛ Differences between OODBMS and RDBMS *[Imp]*

| OODBMS | RDBMS |
|---|---|
| Data in OODBMS is stored as objects. | Data in RDBMS is stored in tabular format. |
| It can handle large and complex data. | It handles simple data. |
| OODBMS stores data as well as methods to use it. | RDBMS stores data only. |
| OID is used to uniquely identify objects. | Primary key is used to identify objects. |
| OODBMS provides powerful query languages such as OQL. | RDBMS typically use SQL for querying and manipulating data. |

---

## # What is object relational model?

**Ans:** The object-relational model (ORM) is a data model that combines features of both object-oriented programming (OOP) and relational database management systems (RDBMS). It aims to bridge the gap between the OOP and RDBMS.

In the object relational model, data is organized into objects that have attributes (properties) and methods (functions) just like in OOP. These objects can be directly mapped to relational database tables, where each object corresponds to a row in the table, and each attribute corresponds to a column.

**Key Features:**
1. **Inheritance:** (allows objects to inherit attributes and behaviours).
2. **Complex Data Types:** (arrays, sets, and user-defined types).
3. **Object Identity:** (have a unique identity).
4. **Methods and Functions.**
5. **Querying.**

---

## # Define state of an object. Distinguish between persistent and transient objects. *[Imp]*

**Ans:** The **state of an object** refers to the set of values stored in its attributes or properties at any given time. The state defines the current condition or snapshot of an object, including the values of its data and any other relevant information.

| Persistent Objects | Transient Objects |
|---|---|
| These are the objects with long-term existence. | These are the objects with short-term existence. |
| State is stored in persistent medium (e.g. database). | State is not automatically stored beyond program execution. |
| Exists beyond the scope of a single program execution. | Exist only during the execution of a program or specific operation. |
| It enables data persistance and durability. | It is used for temporary data processing, immediate computations etc. |
| State is retained across different program invocations. | State is lost once the program or operation ends. |

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2077) that maps to Unit 2: Object and Object Relational Databases._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★★★ **Difference between structured and unstructured complex objects.** — _asked 5×: 2077 (old), 2074 (old), 2072 (old), 2071 (old), 2070 (old)_
    - [2077 (old) [1+5]] What is complex object? What is the difference between structured and unstructured complex objects?
    - [2074 (old)] What are the differences between structured and unstructured complex objects? Explain.
    - [2072 (old)] What are the differences between structured and unstructured complex objects? Explain.
    - [2071 (old)] What is the difference between structured and unstructured complex object? Differentiate identical versus equal objects with examples.
    - [2070 (old)] Distinguish between structured and unstructured complex objects.
- ★★★ **Explain object database concepts / features / benefits of OODB.** — _asked 4×: 2079 A, 2081 A, Model Set B, 2071 (old)_
    - [2079 Section A [8+2]] What are different concepts and features of object oriented databases? What is object relational model?
    - [2081 Group A [5+5]] Explain different object database concepts in brief. What are type constructors?
    - [Model Set Section B] What are the benefits of object-oriented database? What is object identity?
    - [2071 (old)] What are the advantages and disadvantages of OODBMS?
- ★★★ **What is the ODMG object model?** — _asked 4×: 2079 B, 2080 B, 2081 B, 2076 (old)_
    - [2079 Section B [1.5+3.5]] Define ODMG Object model? What is Object Query Language(OQL)?
    - [2080 Section B [2.5+2.5]] What is ODMG object model? What is object definition language?
    - [2081 Group B [5]] Explain ODMG object model.
    - [2076 (old)] Write short notes on: ODMG
- ★★ **Object persistence: persistent vs transient objects, naming and reachability, OID.** — _asked 3×: 2082 B, 2071 (old), 2069 (old)_
    - [2082 Section B [5]] How do you specify object persistence via naming and reachability?
    - [2071 (old)] Define state of an object. Distinguish between persistent and transient objects.
    - [2069 (old)] What is OID? How persistent objects are maintained in OO database?
- ★★ **Define object-relational database. Discuss object-relational features of SQL.** — _asked 3×: 2077 (old), 2073 (old), 2072 (old)_
    - [2077 (old) [1+5]] Define object relational database. Discuss object relational features of SQL.
    - [2073 (old)] What is object relational database? Discuss object relational features of SQL.
    - [2072 (old)] What are the object relational features that have been included in SQL-99?
- ★★ **Differences and similarities between objects and literals in the ODMG object model.** — _asked 3×: 2072 (old), 2071 (old), 2070 (old)_
    - [2072 (old)] What are the differences and similarities between objects and literals in the ODMG Object Model?
    - [2071 (old)] What are the differences and similarities between objects and literals in the ODMG object model?
    - [2070 (old)] What is the difference between an object and a literal in the object oriented data model (OODM)? [word "literal" missing in the source copy]
- ★ **Compare object-oriented database with object-relational database.** — _asked 2×: 2080 A, 2069 (old)_
    - [2080 Section A [3+7]] Compare object oriented database with object relational database. What are different object database features that have been included in SQL ?
    - [2069 (old)] Distinguish object oriented database and object relational databases.
- ★ **Discuss the type constructors used in object-oriented databases.** — _asked 2×: 2077 (old), 2075 (old)_
    - [2077 (old) [4+2]] Discuss various type constructors used in object-oriented database. How are they used to create complex objects?
    - [2075 (old) [2+4]] What are the benefits of using object oriented databases over relational databases? Discuss different type of constructors used in object oriented databases.
- ★ **Discuss encapsulation and how it is used to create abstract data types.** — _asked 2×: 2074 (old), 2073 (old)_
    - [2074 (old)] Discuss the concept of encapsulation, and tell how it is used to create abstract data types.
    - [2073 (old)] Define encapsulation. How is it used to create abstract data types?
- ★ **Distinguish single, multiple and selective inheritance.** — _asked 2×: 2072 (old), 2071 (old)_
    - [2072 (old)] How do single inheritance, multiple inheritance and selective inheritance differ?
    - [2071 (old)] Distinguish multiple inheritance and selective inheritance in OO concepts.
- **Describe about the different graphical notations for representing ODL schemas.** — _asked 1×: 2082 B_
- **Explain object query language (OQL) with suitable example.** — _asked 1×: Model Set B_
- **How do object relational database support multi-valued and composite attributes? Discuss with example.** — _asked 1×: 2076 (old)_
- **Explain the following terms: SQL:2003** — _asked 1×: 2074 (old)_
- **Explain the following terms: Extent** — _asked 1×: 2070 (old)_
- **What are the main differences between designing a relational database and an object database?** — _asked 1×: 2070 (old)_
- **What are the advantages and disadvantages of extending the relational data model by means of ORDBMS?** — _asked 1×: 2070 (old)_
- **Describe different implementation issues with object relational database system.** — _asked 1×: 2069 (old)_

<!-- past-questions-auto-section -->
