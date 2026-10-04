# UNIT-1: Enhanced Entity Relationship Model and Relational Model

> *Syllabus: 8 Hrs.* · Source: `pdf notes/ADBMS-Unit-1.pdf` (18 pages)

---

## # E-R Model (Revise) *[Lesser imp — Not imp. exam point of view]*

E-R model stands for **Entity-Relationship model**. E-R model is used to model the **logical view of the system from data perspective**. Entity, Entity Type, Entity Set are the components of E-R model.

**Entity:** An entity may be an object with a physical existence like: a particular person, car, house, employee, company etc.

**Entity Type:** A collection of similar entities is known as entity type.

**Entity Set:** Set of all entities is called an entity set. For example the set of all persons who are customer at a given bank can be defined as the entity set customer, loan etc.

### ⊛ Symbols Used in ER Diagram

| Symbol | Meaning |
|---|---|
| Rectangle `[ E ]` | Entity Set |
| Rectangle with a diamond inside | Associative Entity |
| Double rectangle `[[ E ]]` | Weak Entity |
| Ellipse `( A )` | Attribute |
| Double ellipse `(( A ))` | Multi-valued attribute |
| Dashed ellipse | Derived attribute |
| Ellipse with underlined name `( A̲ )` | Primary key attribute |
| Diamond `< R >` | Relationship |
| Double diamond `<< R >>` | Identifying Relationship |
| Diamond with plain lines on both sides | Many to many relationship |
| Diamond with an arrow on one side | Many to one relationship |
| Triangle with double line on top | Total generalization |
| Triangle labelled `ISA` | ISA (specialization or generalization) |

*(See PDF p.1 for the drawn symbols.)*

---

### ⊛ Attributes
An entity is represented by set of characteristics called **attributes**. Each attribute has set of values called **domain**.
*E.g.* possible attributes of loan entity set has loan number and loan amount, similarly the domain of attribute might be a set of a positive integers.

### ⊛ Strong and Weak Entity Set
An entity set may not have sufficient attributes to form a primary key. Such an entity set is termed as a **weak entity set**. An entity set that has a primary key is termed as a **strong entity set**. For a weak entity set to be meaningful, it must be associated with another entity set, called the **identifying entity set**. The relationship associating the weak entity set with the identifying entity set is called the **identifying relationship**.

### ⊛ Keys
Set of one or more attributes whose values are distinct for each individual entity in the entity set is called **key**, and its values can be used to identify each entity uniquely. There are different types of keys which are:

- **Super Key:** A super key is a set of one or more attributes which allows us to identify uniquely in entity set. *E.g.* Customer name and social-security is a super key for an entity set customer.
- **Candidate Key:** A super key which does not have any proper subset is called candidate key. For example, student-id is candidate key of the entity set student but set of attributes {roll-number, name, program, semester, section} is not candidate key of the entity set student.
- **Primary Key:** A primary key is a candidate key that is choosen by the database designer as the principle means of uniquely identifying entities within an entity set.
- **Composite Key:** If primary key contains more than one attribute, then it is called composite key.
- **Foreign Key:** A set of attributes that is used to establish reference to primary key of another table is called foreign key. It is used to establish relationship between two tables.

---

## # Extended or Enhanced E-R model (EER model) *[Imp]*

The ER modeling concepts are not sufficient for representing new database applications, which are more complex than traditional applications. To model modern complex systems such as: databases for engineering design and manufacturing (CAD/CAM), telecommunications, GIS, etc. it is not enough with E-R model. Thus, modeling of such systems can be made easy with the help of enhanced E-R model. The enhanced ER model includes all of the concepts introduced by the ER model. Additionally it includes the concepts of a **subclass and super class**, along with the concepts of **specialization and generalization**. There are basically four concept of EER-model which are as follows:

### 1) Subclass/super class relationship

**Super class** is an entity type that has a relationship with one or more subtypes. An entity can't exist in database by being member of any super class. For example: Shape super class is having sub groups as Square, Circle, Triangle.

**Sub class** is a group of entities with unique attributes. Sub class inherits properties and attributes from its super class. For example: Square, Circle, Triangle are the sub class of Shape super class.

```
          Super class →  [ Shape ]
                            |
                           (d)
                         /  |  \
                [Square] [Circle] [Triangle]
                \___________________________/
                          sub classes
```
*(See PDF p.3.)*

### 2) Specialization and Generalization

**Specialization** is a process that defines a group entities which is divided into sub groups based on their characteristic. It is a **top down approach**, in which one higher entity can be broken down into two lower level entity. For example:

```
        [ Employee ]
             |           │ Top-down approach
           <ISA>         ↓ (Specialization)
          /     \
  [Developer]  [Tester]
        Fig: Specialization
```

**Generalization** is the process of generalizing the entities which contains the properties of all the generalized entities. It is a **bottom-up approach**, in which two lower level entities combine to form a higher level entity. It is the **reverse process of specialization**. For Example:

```
          [ Animal ]
              |          ↑ Bottom-up approach
            <ISA>        │ (Generalization)
          /   |   \
    [Tiger] [Lion] [Elephant]
        Fig: Generalization
```

### 3) Category or Union

**Category** represents a single super class or sub class relationship with **more than one super class**. It can be a total or partial participation. For example: Car booking, car owner can be a person, a bank (which holds possession on a car), or a company. Here, Owner is a subset of the union of the three super classes Company, Bank, and Person.

```
   [Person]     [Bank]     [Company]
        \          |          /
         \_______ (U) _______/
                   |
               [ Owner ]
        Fig: Categories (Union)
```

### 4) Aggregation

It is a process that represent a relationship between a **whole object and its component parts**. It shows a relationship between objects and viewing the relationship as an object. It is a process when **two entity is treated as a single entity**.

```
   ┌ - - - - - - - - - - - - - - - - - - ┐
   | [College] ──── <Offer> ──── [Course] |
   └ - - - - - - - - - | - - - - - - - - ┘
                       |
                   <Enquiry>
                       |
                   [Student]
        Fig: Aggregation
```
*(The dashed box — College–Offer–Course — is treated as one entity that takes part in the Enquiry relationship. See PDF p.5.)*

---

## # Constraints on Specialization and Generalization *[Imp]*

There are two constraints that may apply to a specialization/generalization called **participation constraints** and **disjoint constraints**.

### 1) Participation constraints
Participation constraint determines whether every member in the superclass must participate as a member of a subclass. It may be **mandatory** or **optional**. A relationship with mandatory participation specifies that every member in the superclass must also be a member of a subclass. A relationship with optional participation specifies that a member of a superclass need not belong to any of its subclasses.

```
        [Student]                         [University Member]
            |                                     |
          <ISA> {Mandatory}                     <ISA> {Optional}
         /         \                           /        \
  [Graduate]  [Undergraduate]             [Staff]    [Student]
  Fig: Mandatory participation            Fig: Optional participation
```

### 2) Disjoint Constraints
Disjoint constraint describes the relationship between members of the subclasses and indicates whether it is possible for a member of a superclass to be a member of one, or more than one subclass. The disjoint constraint only applies when a superclass has more than one subclass. To represent a disjoint superclass/subclass relationship, **"Or"** is placed next to the participation constraint within the curly brackets.

```
             [Student]
                 |
               <ISA> {Or}
              /        \
       [Graduate]   [Undergraduate]
            Fig: Disjoint
```

---

## # Relational Model Revised *[Very less imp, exam point of view]*

Relational data model represents the logical view of how data is stored in the relational databases. In relational model, the data and relationships are represented by collection of inter-related tables. Each table is a group of column and rows, where **column represents attribute** of an entity and **rows represent records**.

**Student** — Relation (Table); `Stu_id` = Primary Key Attribute; columns = Attributes; rows = Records

| Stu_id (PK) | Stu_name | Stu_address | Dept_id |
|---|---|---|---|
| 10 | Maya | Palpa | 1 |
| 11 | Abin | Kathmandu | 2 |
| 12 | Aarav | Kathmandu | 1 |
| 13 | Ashna | Pokhara | 3 |
| 14 | Manisha | Pokhara | 4 |
| 15 | Manish | Banepa | 2 |

### ⊛ Keys in DBMS

Keys are very important part of Relational database model. They are used to establish and identify relationships between tables and also to uniquely identify any record or row of data inside a table. A Key can be a single attribute or a group of attributes, where the combination may act as a key. Following are some of the types of keys in DBMS:

1. **Super Key:** A super key of an entity set is a set of one or more attributes whose values uniquely determine each entity in the entity set.
2. **Candidate Keys:** Candidate keys are defined as the **minimal set of fields** which can uniquely identify each record in a table. It is an attribute or a set of attributes that can act as a Primary Key for a table to uniquely identify each record in the table.
3. **Primary Key:** Primary key is a candidate key that is most appropriate to become the main key for any table. It is a key that can uniquely identify each record in a table.
4. **Composite Key:** Key that consists of two or more attributes that uniquely identify any record in a table is called Composite key.
5. **Foreign Key:** Foreign keys are the columns of a table that points to the primary key of another table.
6. **Alternate Key/Secondary Key:** Out of all candidate keys, only one gets selected as primary key, remaining keys are known as alternate or secondary keys.

### ⊛ Types of Joins

Joins can be simply defined as the combining or merging the related tuples from the two different relations into a single type. It is similar to Cartesian product, but in Cartesian product we get all possible combinations of relations while in join only those combinations can be formed that satisfies some matching conditions. Following are the types of joins:

#### 1) Inner Join
In an inner join, only those tuples that satisfy the matching criteria are included while rest are excluded. Inner joins are further of following three types:

1. **Theta join:** The theta join condition consists of one of the comparision operators (`=, <, <=, >, >=, <>`).
2. **Equi join:** When join condition is `=`, the operation is called equi join.
3. **Natural join:** Natural join can only be performed if there is a common attribute (column) between the relations. The name and type of attribute must be same. The natural join performs a join by equating the attributes with the same name and then **eliminates duplicate attributes**.

> *Note: Join operation is denoted by symbol ⋈*

**Example:**

*Department*

| Dept_id | Dept_name | Dept_block_no |
|---|---|---|
| 1 | Computer | 100 |
| 2 | Mathematics | 200 |
| 3 | Economics | 300 |

*Staff*

| Staff_id | Staff_name | Dept_id |
|---|---|---|
| 11 | Mohan | 1 |
| 22 | Pratima | 2 |
| 33 | Madan | 1 |

**Inner (theta) join** based on condition `Dept_id (Department) > Dept_id (Staff)`:

| D.Dept_id | Dept_name | Dept_block_no | Staff_id | Staff_name | S.Dept_id |
|---|---|---|---|---|---|
| 2 | Mathematics | 200 | 11 | Mohan | 1 |
| 2 | Mathematics | 200 | 33 | Madan | 1 |
| 3 | Economics | 300 | 11 | Mohan | 1 |
| 3 | Economics | 300 | 22 | Pratima | 2 |
| 3 | Economics | 300 | 33 | Madan | 1 |

**Equi join** (i.e. based on condition `=`):

| D.Dept_id | Dept_name | Dept_block_no | Staff_id | Staff_name | S.Dept_id |
|---|---|---|---|---|---|
| 1 | Computer | 100 | 11 | Mohan | 1 |
| 1 | Computer | 100 | 33 | Madan | 1 |
| 2 | Mathematics | 200 | 22 | Pratima | 2 |

**Natural join** *(handwritten side note, Nepali: here the same-attribute column is kept once — the duplicate is eliminated)*:

| Dept_id | Dept_name | Dept_block_no | Staff_id | Staff_name |
|---|---|---|---|---|
| 1 | Computer | 100 | 11 | Mohan |
| 1 | Computer | 100 | 33 | Madan |
| 2 | Mathematics | 200 | 22 | Pratima |
| 3 | Economics | 300 | NULL | NULL |

> *Transcriber's note: the PDF table keeps both Dept_id columns and includes the Economics/NULL row. A pure natural join drops the duplicate column and would **not** include the unmatched Economics row (that row belongs to a left outer join). See PDF p.8.*

#### 2) Outer Join
In an outer join, along with tuples that satisfy the matching criteria, we also include some or all tuples that do not match the criteria.

1. **Left Outer Join (⟕):** It allows keeping all tuple in left relation. However, if there is no matching tuple found in right relation, then the attributes of right relation in the join result are filled with NULL values.
2. **Right Outer Join (⟖):** This operation allows keeping all tuple in the right relation. However, if there is no matching tuple found in the left relation, then the attributes of the left relation in the join are filled with NULL values.
3. **Full Outer Join (⟗):** It includes all tuples from left relation and right relation. In a full outer join, all tuples from both relations are included in the result, irrespective of matching condition.

**Example:**

*Department*

| Dept_id | Dept_name | Dept_block_no |
|---|---|---|
| 1 | Computer | 100 |
| 3 | Economics | 300 |

*Staff*

| Staff_id | Staff_name | Dept_id |
|---|---|---|
| 11 | Mohan | 1 |
| 22 | Pratima | 1 |

**Left Outer Join:**

| D.Dept_id | Dept_name | Dept_block_no | Staff_id | Staff_name | S.Dept_id |
|---|---|---|---|---|---|
| 1 | Computer | 100 | 11 | Mohan | 1 |
| 1 | Computer | 100 | 22 | Pratima | 1 |
| 3 | Economics | 300 | NULL | NULL | NULL |

- *Similarly for **Right Outer Join**: write the rows whose id matches; where a right-side row has no match, put NULL on the left side. (For more refer to 4th sem DBMS note unit-5.)*
- *Similarly for **Full Outer Join**: write all matching rows as above, and for the non-matching cases put NULL on the left and right side respectively.*

*(Side notes in the PDF are in Nepali; translated above. See PDF p.9.)*

---

## # Converting ER model to Relational Model *[Imp]*

ER-to-Relational Mapping Algorithm consists of following steps:

- **Step 1:** Mapping of Regular Entity Types
- **Step 2:** Mapping of Weak Entity Types
- **Step 3:** Mapping of Multivalued attributes
- **Step 4:** Mapping of Composite attributes
- **Step 5:** Mapping of Binary 1:1 Relation Types
- **Step 6:** Mapping of Binary 1:N Relationship Types
- **Step 7:** Mapping of Binary M:N Relationship Types
- **Step 8:** Mapping of N-ary Relationship Types

### 1) Mapping of Regular Entity Types
An entity set is mapped to a relation in a straightforward way: Each simple attribute of the entity set becomes an attribute (column) of the table and primary key of the entity set becomes primary key of the relation.

ER: `Book` with attributes <u>ISBN</u>, Title, Category, Price, Pages, Year →

**Book**(<u>ISBN</u>, Title, Category, Price, Pages, Year)

### 2) Mapping of Weak Entity Types
A weak entity set does not have its own primary key and always participates in one-to-many relationship with owner entity set and has total participation. For a weak entity set we create a relation that contains all simple attributes. In addition, relation for weak entity set contains primary key of the owner entity set as foreign key and its primary key is formed by combining partial key and primary key of the owner entity set.

ER: `Book` (<u>ISBN</u>, Title, Category, Price, Pages, Year) —⟨Has⟩— weak entity `Edition` (partial key Edition-no, Type) →

**Edition**(<u>ISBN</u>, <u>Edition-no</u>, Type)

### 3) Mapping of Multivalued and Composite attributes
If an entity has **composite attributes**, no separate column is created for composite attribute rather columns are created for component attributes of the composite attribute. For a **multivalued attribute**, separate relation is created with primary key of the entity set and multivalued attribute itself.

ER: entity (drawn as `Book`) with <u>Aid</u>, Aname (derived/dashed), composite Address → {District, Home-Town}, multivalued Email →

- (<u>Aid</u>, Aname, District, Home-Town)
- (<u>Aid</u>, Email)

### 4) Mapping of Binary 1:1 Relation Types
For a binary one to one relationship set, separate relation is not created rather primary key of an entity set is included in relation for another entity set as a foreign key. It is better to include foreign key into the entity set with **total participation** in the relationship.

ER: `University` (<u>Uname</u>, ESTD, Type, Location) —⟨Has⟩— `Rector` (<u>Rname</u>, Age) →

- **University**(<u>Uname</u>, ESTD, Type, Location)
- **Rector**(<u>Rname</u>, Uname, Age, Sex)

### 5) Mapping of Binary 1:N Relation Types
For binary one-to-many relationship identify the relation that represent the participating entity type at the **N-side** of the relationship type and then include primary key of one side entity set into many side entity set as foreign key. Separate relation is created for the relationship set only when the relationship set has its own attributes.

ER: `Publisher` (<u>Pid</u>, Pname, ESTD, City) —1—⟨Publishes⟩—N— `Book` (<u>BN/ISBN</u>, Title, Price, Pages) →

- **Publisher**(<u>Pid</u>, Pname, ESTD, City)
- **Book**(<u>ISBN</u>, Title, Price, Pages, Pid)

### 6) Mapping of Binary M:N Relation Types
For a binary Many-to-Many relationship type, separate relation is created for the relationship type. Primary key for each participating entity set is included as foreign key in the relation and their combination will form the primary key of the relation.

ER: `Author` (<u>Aid</u>, Aname, Email) —M—⟨Reviews (Rating)⟩—N— `Book` (<u>ISBN</u>, Title, Price, Year, Pages) →

- **Book**(<u>ISBN</u>, Title, Pages, Price, Year)
- **Author**(<u>Aid</u>, Aname, Email)
- **Reviews**(<u>ISBN</u>, <u>Aid</u>, Rating)

### 7) Mapping of N-ary Relationship Types
For each n-ary relationship set for n>2, a new relation is created. Primary keys of all participating entity sets are included in the relation as foreign key attributes.

ER: ternary `Enrolls` between `Student` (<u>Sid</u>, Sname, Level), `University` (<u>Uname</u>, ESTD, Location) and `Course` (<u>Cid</u>, Cname, Credit) →

- **Student**(<u>Sid</u>, Sname, Level)
- **University**(<u>Uname</u>, ESTD, Location)
- **Course**(<u>Cid</u>, Cname, Credit)
- **Enrolls**(<u>Sid</u>, <u>Uname</u>, <u>Cid</u>)

*(ER diagrams for each step: see PDF pp.10–12.)*

---

## # Converting EER model to Relational Model *[Imp]*

If EER model to relational model asked in exam, first we will write all the steps to convert ER model to relational model in short, additionally we will also write following steps:

### 8) Mapping Specialization/Generalization to ER
Here we set primary key of super class to their subclass as their foreign key. If subset class are disjoint and complete then relation for a subclass entity set includes all attributes of super class entity set and all of its attributes.

ER: `Student` (<u>Sid</u>, Dept) —ISA→ `Graduate` (Age), `Under Graduate` (Class)

**Method 1:** All entities in relationship are mapped to individual tables:
- **Student**(<u>Sid</u>, Dept)
- **Graduate**(<u>Sid</u>, Age)
- **Under Graduate**(<u>Sid</u>, Class)

**Method 2:** Only subclasses are mapped to the table. Attributes in super class are duplicated in all subclasses:
- **Graduate**(<u>Sid</u>, Dept, Age)
- **Under Graduate**(<u>Sid</u>, Dept, Class)

**Method 3:** Only super class are mapped to the table. Attributes of subclass are taken to superclass:
- **Student**(<u>Sid</u>, Dept, Age, Class)

### 9) Mapping Aggregation to ER
In relational model separate relation is created for this relationship set and relation contains primary key of associated entity set and relationship set and its own attributes.

ER: `College` (<u>Cid</u>, Cname, Address) —⟨Offer⟩— `Course` (<u>CoId</u>, CoName); the aggregated (College–Offer–Course) —⟨Enquiry⟩— `Student` (<u>Sid</u>, Sname) →

- **College**(<u>Cid</u>, CName, Address)
- **Course**(<u>CoId</u>, CoName)
- **Enquiry**(<u>Sid</u>, Sname, Cid, CoId)

*(Diagrams: see PDF pp.13–14.)*

---

## # SQL and Advanced Features

SQL stands for **Structured Query Language**. It is used for storing and managing data in relational database management system (RDBMS). It is a standard language for Relational Database System. It enables a user to create, read, update and delete relational databases and tables.

### SQL Features

#### 1) Data Definition Language (DDL)
It contains commands which defines data.
1. **Create:** It is used to create table.
   ```sql
   create table tablename (attribute1 datatype, ..., attributen datatype);
   ```
2. **Drop:** It is used to delete the table including all the attributes.
   ```sql
   drop table tablename;
   ```
3. **Alter:** It is used to modify the structure of table.
   ```sql
   alter table tablename (new column1 datatype, ..., new columnn datatype);
   ```
4. **Rename:** It is used to rename existing table.
   ```sql
   rename old_table_name to new_table_name;
   ```

#### 2) Data Manipulation Language (DML)
Data Manipulation Language contains commands used to manipulate the data.
1. **Insert:** It is used to insert a set of values into the table.
   ```sql
   insert into tablename values (attribute1 datatype ...);
   ```
2. **Delete:** It is used to delete particular tuple or rows from the table.
   ```sql
   delete from tablename where condition;
   ```
3. **Update:** It updates the tuples in a table.
   ```sql
   update tablename set tuplename = 'attributename';
   ```

### Advance SQL Features *[Imp]*

1. **SQL Union:** The purpose of the SQL UNION query is to combine the results of two queries together **while removing duplicates**.
   ```sql
   [SQL Statement1]
   UNION
   [SQL Statement2];
   ```
2. **SQL Union All:** The purpose of the SQL UNION ALL command is to combine the results of two queries together **without removing any duplicates**.
   ```sql
   [SQL Statement1]
   UNION ALL
   [SQL Statement2];
   ```
3. **SQL Intersect:** The purpose of this command is to combine the results of two SQL statement and returns only data that are **present in both** SQL statements.
   ```sql
   [SQL Statement1]
   INTERSECT
   [SQL Statement2];
   ```
4. **SQL Minus:** The MINUS command operates on two SQL statements. It takes all the results from the first SQL statement, and then subtract out the ones that are present in the second SQL statement to get the final result set. If the second SQL statement includes results not present in the first SQL statement, such results are ignored.
   ```sql
   [SQL Statement1]
   MINUS
   [SQL Statement2]
   ```
5. **SQL Limit:** The LIMIT command restricts the number of results returned from a SQL statement.
   ```sql
   [SQL Statement1]
   LIMIT [N];   -- where [N] is the no. of records to be returned
   ```

---

## # File Structures *[Imp]*

A file is a sequence of records stored in binary format. A **file structure** is a combination of representations for data in files. It is a collection of operations for accessing the data. It enables applications to read, write and modify data.

The main goal of developing file structures is to **minimize the number of trips to the disk** in order to get desired information.

### File Organization
File organization defines how file records are mapped onto disk blocks. We have four types of file organization to organize file records:

1. **Heap File Organization:** When a file is created using Heap File Organization, the Operating System allocates memory area to that file without any further accounting details. File records can be placed anywhere in that memory area. It is the responsibility of the software to manage the records. Heap File does not support any ordering, sequencing, or indexing on its own.
2. **Sequential File Organization:** Every file record contains a data field (attribute) to uniquely identify that record. In sequential file organization, records are placed in the file in some sequential order based on the unique field or search key.
3. **Hash File Organization:** Hash file organization uses Hash function computation on some fields of the records. The output of the hash function determines the location of disk block where the records are to be placed.
4. **Clustered File Organization:** Clustered file organization is not considered good for large databases. In this mechanism, related records from one or more relations are kept in the same disk block, that is, the ordering of records is not based on primary key or search key.

---

## # Hashing *[Imp]*

In large database, it is not possible to search all the indexes to obtain the required data. Hashing helps to find the **direct location of a specific data record on the disk without using indexing**. Here, data blocks, also called **data buckets**, store data. A **hashing function** is a mathematical function. It helps to generate the addresses of those data blocks. Furthermore, the hashing function can select any column value to generate the address, but it usually uses the primary key to generate the address of the data block.

There are two types of hashing as **static** and **dynamic**. In static hashing, the resultant data bucket address is always the same. However, static hashing causes **bucket overflowing**. Dynamic hashing is a solution to this issue. In dynamic hashing, data bucket increases or decreases depending on number of records.

---

## # Indexing *[Imp]*

When executing SQL queries, it takes some amount of time to access data from the disk. An **index** is a data structure that helps to find and access data in a table of a database quickly. Indexing technique reduces the number of disks accessed to process queries.

An index consists of two sections: a **search key** and a **data reference**. The search key contains the primary key or the candidate key of the table. Data reference holds the address of the disk block that has value corresponding to that value.

**Types:**
1. **Ordered Indexing:** Indices are sorted, making data searching faster.
2. **Primary Indexing:** When the index is based on the primary key of the table, it is called a primary index.
3. **Secondary Indexing:** It contains another level of indexing to minimize size of mapping.
4. **Clustered indexing:** It uses a combination of two or more columns to create an index. A group of record consists of records with the same characteristics. And these groups create the indexes.

### ⊛ Differences between Indexing and Hashing *[Imp]*

| Indexing | Hashing |
|---|---|
| It is a technique that allows to quickly retrive records from database file. | It is a technique that allows to search location of desired data on disk. |
| It is used to increase performance of database. | It is used to retrive items from database faster. |
| It does not work well for large databases. | Works well for large databases. |
| It uses data reference that holds the address of disk block with the value corresponding to key. | It uses mathematical function called hash function to calculate location. |
| Types of indexing are primary, secondary, ordered, and clustured. | Types of hashing are static and dynamic hashing. |

### ⊛ Differences between Specialization and Generalization *[Imp]*

| Specialization | Generalization |
|---|---|
| Top-down approach. | Bottom-up approach. |
| Size of schema gets increased. | Size of schema gets reduced. |
| Applied to a single entity. | Normally applied to group of entities. |
| It is a process of creating subgroups within an entity set. | It is a process of creating groups from various entity sets. |
| It consists inheritance. | No inheritance. |

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2077) that maps to Unit 1: Enhanced ER Model and Relational Model._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★★ **How do you convert / map an EER design to a relational design? Illustrate with an example.** — _asked 4×: 2082 B, 2077 (old), 2074 (old), 2069 (old)_
    - [2082 Section B [5]] How do you map EER to relation? Illustrate with an example.
    - [2077 (old) [6]] How can you convert an EER design to a relational design? Discuss with suitable example.
    - [2074 (old)] Explain the process of EER to relational mapping with example.
    - [2069 (old)] How can you convert an EER design to relational design? Discuss with suitable example.
- ★★ **Explain the features of the Enhanced ER (EER) model.** — _asked 3×: 2080 A, Model Set A, 2076 (old)_
    - [2080 Section A [7+3]] Explain different features of enhanced ER(EER) model. Compare specialization with generalization.
    - [Model Set Section A] Explain enhanced entity relationship model in detail. What is aggregation?
    - [2076 (old) [2+4]] Why do we need extended ER modeling? Discuss class/subclass relationship with example.
- ★★ **Explain the constraints on specialization and generalization (disjoint vs overlap, total vs partial).** — _asked 3×: 2081 B, 2082 B, 2073 (old)_
    - [2081 Group B [5]] Explain different constraints of specialization and generalization.
    - [2082 Section B [5]] Discuss the two main types of constraints on specializations and generalizations.
    - [2082 Section B [5]] Distinguish between dis-jointness and overlap constraints.
    - [2073 (old)] Discuss different constraints of specialization and generalization.
- ★★ **Explain / differentiate specialization and generalization with example.** — _asked 3×: Model Set B, 2072 (old), 2069 (old)_
    - [Model Set Section B] Explain specialization and generalization with example.
    - [2072 (old)] Differentiate between specialization and generalization with example.
    - [2069 (old)] Explain the following terms: Specialization and generalization in an EER model
- ★ **Why is indexing important? (multilevel index; short note on indexing)** — _asked 2×: 2079 B, Model Set B_
    - [2079 Section B [3.5+1.5]] Why indexing is important to store data in database?What’s multilevel index?
    - [Model Set Section B] Write short notes on: a) Indexing b) MapReduce _(also Unit 4)_
- ★ **What is aggregation? Explain with example.** — _asked 2×: 2079 B, 2080 B_
    - [2079 Section B [5]] What is aggregation? Explain with example.
    - [2080 Section B [5]] Explain aggregation with suitable example.
- ★ **Why is hashing important / how does it improve database efficiency?** — _asked 2×: 2080 B, 2081 B_
    - [2080 Section B [3+2]] Why hashing is important to store data in databases? What is primary file organization?
    - [2081 Group B [1.5+3.5]] What is hashing? How does hashing improve database efficiency?
- ★ **Explain superclass/subclass (supertype/subtype) with an example.** — _asked 2×: 2082 B, 2072 (old)_
    - [2082 Section B [5]] Discuss about super type and sub type with an example.
    - [2072 (old)] Explain the following terms: Subclass vs superclass
- ★ **Draw an ER diagram for a hospital with patients, doctors and a log of tests.** — _asked 2×: 2073 (old), 2070 (old)_
    - [2073 (old)] Draw an ER diagram for a hospital with a set of patients and a set of doctors. Associate with each patient a log of various tests and examinations conducted.
    - [2070 (old)] Draw an ER diagram for a hospital with a set of patients and a set of doctors. Associate with each patient a log of various tests and examinations conducted.
- **Design and EER model for library management system having generalization and specialization hierarchies. The EER model should have disjoint and overlapping constraints with at least one of the entities having total participation. Use your own assumption for other concepts. Now convert the EER diagram into its equivalent relational model.** — _asked 1×: 2079 A_
- **Write short notes on: Integrity constraint** — _asked 1×: 2075 (old)_

<!-- past-questions-auto-section -->
