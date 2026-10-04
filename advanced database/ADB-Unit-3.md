# UNIT-3: Query Processing and Optimization

> *Syllabus: 7 Hrs.* · Source: `pdf notes/ADBMS-Unit-3.pdf` (8 pages)

---

## # Concept of Query Processing *[Imp]*

Query processing is the process of executing a database query or request for information. It involves several steps that transform a high-level query written in a programming language (such as SQL) into instructions that can be understood and executed by database management system (DBMS).

### Steps involved in query processing
1. **Parsing and Validation:** The DBMS first parses the query to check its syntax and ensure that it conforms to the language's grammer rules. It verifies the query's structure and validates it for correctness.
2. **Semantic analysis:** The DBMS performs semantic analysis to ensure that the query makes sense in the context of the database schema and the available data. It checks for things like table and column existence, data types etc.
3. **Query Optimization:** It explores different execution plans to determine the most efficient way to retrive the requested data. Optimization is performed by **optimizer** which considers factors like indexes, statistics, join algorithms and other techniques.
4. **Plan generation:** It specifies the sequence of operations to execute query. This plan may involve accessing one or more tables, applying filters, performing joins, and other operations.
5. **Plan execution:** Plan execution may involve disk I/O, memory management, and CPU operations to process the data efficiently.
6. **Result retrieval:** Finally, the DBMS retrives the result set and returns it to the application that initiated the query. The result may be returned in various formats depending on the query and the application's requirements.

---

## # Query Trees *[Imp]*

Query trees, are a **hierarchical representation of the steps and operations** involved in executing a database query. They are used in query processing to outline the logical and physical operations required to retrive the desired data from the database.

```
                    π ENAME                                   } SELECT clause
                       ↑
   σ PNAME='database' AND PNUM=PNO AND                       } WHERE clause
     ENO=ENUM AND BDATE>'1965'
                       ↑
                       ×
                     ↗   ↖
                   ×       [Project]                          } FROM clause
                 ↗   ↖
         [EMPLOYEE]  [WORKSON]
              Fig: An example of query tree
```

A query tree is typically represented as a tree-like structure, with each node representing an operation or transformation applied to the data. The nodes are connected by edges that indicate the flow of data between operations. The **root node represents the final result** of the query, and the **leaf nodes represent the base tables** or data sources being accessed.

### ⊛ Why do we need query trees in query processing?
**Ans:** Following are the reasons to demonstrate why query trees are needed in query processing:
1. **Visualization and Understanding:** Query trees provide a visual representation of the query execution plan, making it easier to understand and analyze the steps involved in processing a query.
2. **Query optimization:** By representing the query execution plan as a tree, the optimizer can efficiently explore and evaluate various plan alternatives to find the most efficient one.
3. **Execution order and data flow:** Query trees define the order in which the operations are performed and how data flows between them.
4. **Query plan caching and reuse:** Query trees can be cached and reused for similar queries with different parameter values. This improves query performance by avoiding re-computation.

---

## # Query Optimization *[Imp]*

Query Optimization refers to the process of improving the performance and efficiency of database queries. It involves the most effective way to retrive data. The primary goal of query optimization is to **minimize the execution time and resource consumption** of a query such as CPU usage, disk I/O, and network traffic.

### ⊛ Why do we need query optimization in databases?
**Ans:** Query optimization is essential in database for following reasons:
1. **Improved Performance:** Query optimization helps improve the performance of database systems by reducing the execution time of queries.
2. **Resource Utilization:** Query optimization aims to minimize resource consumption such as CPU usage, disk I/O, and network traffic.
3. **Cost Reduction:** Query optimization helps reduce costs by minimizing resource usage and improving overall efficiency of query execution.
4. **Scalability:** Optimization techniques such as indexing, caching, and parallel processing help ensure that the system can handle growing workloads and provide consistent performance.
5. **Complex Query Support:** Query optimization techniques consider various factors, such as query rewriting, join ordering, and index selection, to generate effective execution plans for complex queries.
6. **Application Responsiveness:** It provides faster responses, leading better user experiences.

---

## # Heuristics for Query Optimization

Heuristics refer to rules or guidelines that guide decision-making process of the query optimizer. Heuristics are practical techniques based on general principles and assumptions about the behaviour of database systems and the characteristics of queries and data. They are **not guaranteed to always find the optimal solution** but aim to find good solutions within a reasonable amount of time and resources.

### ⊛ Heuristic Rules
- They are used as an optimization technique to modify the internal representation of query.
- Usally, these rules are in the form of query tree or query graph data structure, to improve its performance.
- One of the main heuristic rule is to **apply SELECT operation before applying the JOIN** or other binary operations.
- SELECT and PROJECT reduces the size of the file and hence, should be applied before JOIN or other binary operation.
- Heuristic query optimizer transforms the initial query tree into final query tree using **equivalence transformation rules**.

### ⊛ Some General transformation rules
1. **Cascade of σ:**
   σ<sub>C1 AND C2 AND … AND Cn</sub>(R) ≡ σ<sub>C1</sub>(σ<sub>C2</sub>(…(σ<sub>Cn</sub>(R))…))
2. **Commutativity of σ:**
   σ<sub>C1</sub>(σ<sub>C2</sub>(R)) ≡ σ<sub>C2</sub>(σ<sub>C1</sub>(R))
3. **Commutating σ with π:**
   π<sub>A1, A2, …, An</sub>(σ<sub>C</sub>(R)) ≡ σ<sub>C</sub>(π<sub>A1, A2, …, An</sub>(R))
4. **Commutating of ⋈ AND ×:**
   R ⋈<sub>C</sub> S ≡ S ⋈<sub>C</sub> R
   R × S ≡ S × R
5. **Commutating of set operations (∪, ∩, −):**
   R ∪ S ≡ S ∪ R, R ∩ S ≡ S ∩ R, **R − S ≢ S − R**

---

## # Query Optimization Strategies *[V. Imp]*

Query Optimization strategies for lowering the execution time or increasing the performance of queries include following:

### 1) Cost Based Optimization
Cost based optimization is a process of selecting lower cost mechanism and is based on the cost of query. The query can use different paths based on indexes, constraints, sorting methods etc. This method mainly uses **statistics** like record size, no. of records, table size, no. of blocks, size of columns and their uniqueness etc.

**Features:**
- It is based on cost of the query to be optimized.
- Query can use a lot of paths: indexes, constraints etc.
- Aim is to choose the most efficient path of implementing query at possible lowest minimum cost in form of an algorithm.
- It depends upon cardinality of input.

### 2) Heuristic Based Optimization
Heuristic based optimization transforms the query-tree by using a set of rules that typically improves execution performances. Some common rules are:
- Perform selection early (reduces the no. of tuples).
- Perform projection early (reduces the no. of attributes).
- Perform most restrictive selection and join operations.

### 3) Semantic Based Optimization
Semantic based optimization uses **constraints specified on the database schema**, such as unique attributes and other more complex constraints, in order to modify one query into another query that is more efficient to execute.

*E.g.*
```sql
SELECT e.lname, m.lname
FROM   EMPLOYEE as e, EMPLOYEE as m
WHERE  e.super_ssn = m.ssn and e.salary > m.salary;
```
*(If a schema constraint says no employee can earn more than their supervisor, the optimizer knows this query returns an empty result and need not execute it.)*

---

## # Choice of Query Execution Plans *[Imp]*

The "Choice of Query Execution Plans" refers to the process of selecting the most efficient and effective plan for executing a database query in a relational database management system. When a query is submitted to a database, the database engine analyzes the query and generates multiple possible execution plans. The goal is to select a plan that **minimizes the overall cost** of executing the query, which typically involves factors such as disk I/O, CPU utilization, and memory consumption.

The optimizer aims to estimate the cost of each plan and selects the one with the lowest estimated cost. Factors that influence the choice of query execution plans include table and index statistics, database configuration settings, available system resources, join conditions etc. By choosing the optimal execution plan, database systems can significantly improve query performance, reduce resource usage, and provide faster response times for users.

**Q. How can you choose the evaluation plans?**
**Ans:** Write above topic "Choice of Query Execution Plans". *(Side note, Nepali: same as above — "query execution plan" and "evaluation plan" are the same; write it adjusting the wording.)*

**Q. How can you measure the cost of query?**
**Ans:** Cost of query is the time taken by the query to hit the database and return the result. Query cost considers the no. of different resources such as: no. of disk accesses, no. of block transfer, size of table, time taken by CPU for executing the query etc. The time taken by CPU is negligible in most system when compared with the no. of disk accesses. If we consider the no. of block transfer as main component in calculating the cost of query, it would include more subcomponents such as Rotational latency, Seek time, Sequential I/O, Random I/O etc.

> **Query Cost = b × t<sub>T</sub> + S × t<sub>S</sub>**
>
> where, b = block transfer; S = seeks; t<sub>T</sub> = time to transfer 1 block; t<sub>S</sub> = time for one seek.
>
> If t<sub>T</sub> = 0.1 ms, t<sub>S</sub> = 4 ms then block size = 4 KB, transfer rate = 40 MB per second.

**Q. How can you express the query to optimized/tree transformation?**
**Ans:** After a high-level query has been parsed into an equivalent relational algebra expression, the query optimizer can perform heuristic rules on the expression and tree, to transform the expression and tree into equivalent but optimized forms.

*E.g.*
```sql
SELECT stu_name, Marks_obtained
FROM   Student, Marks
WHERE  stu_id = 10 and sub_id = 20;
```
Now, the corresponding relational algebra expression is:

π<sub>stu_name, Marks_obtained</sub>(σ<sub>stu_id=10</sub>(σ<sub>sub_id=20</sub>(Student ⋈ Marks)))   *(⋈ = join operation)*

Now, Query tree is as follows:
```
        π stu_name, Marks_obtained
                   |
             σ stu_id=10
                   |
             σ sub_id=20
                   |
                   ⋈
                 /   \
           Student   Marks
```
Here, Cartesian product can be reduced if σ<sub>stu_id=10</sub> operation is performed first. We can also combine the σ<sub>sub_id=20</sub> and cartesian product operations into a more efficient join operation as well as eliminating any unneeded columns before the expensive join performed.
```
              π stu_name, Marks_obtained
                         |
                ⋈ stu_id = sub_id
               /                 \
   π stu_name, stu_id      π marks_obtained, stu_id
          |                          |
     σ stu_id=10                σ sub_id=20
          |                          |
       Student                     Marks
```
*(As drawn in the PDF p.32. The join condition is written `stu_id = sub_id`; logically the two sides join on `stu_id`.)*

---

## # Heuristic query optimization vs. Cost-based query optimization *[Imp]*

| | Heuristic Query Optimization | Cost-based Query Optimization |
|---|---|---|
| **Approach** | Relies on predefined rules or heuristics. | Considers actual cost and statistical information. |
| **Decision-Making** | Based on common knowledge and intution. | Based on estimated costs and statistical analysis. |
| **Complexity** | Simple and easy to implement. | More complex to implement and maintain. |
| **Adaptability** | Does not adapt well to changing data or query workloads. | Can adapt to changing workloads based on updated stats. |
| **Dependency** | Independent of accurate statistical data. | Relies heavily on accurate statistical data. |
| **Overhead** | Low Computational overhead. | Higher computational overhead due to cost estimation. |
| **Plan exploration** | Limited exploration of alternative plans. | Explores various plans and join orders. |

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2077) that maps to Unit 3: Query Processing and Optimization._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★★ **Why do we need query optimization? (with choice of execution plans / techniques)** — _asked 4×: 2079 B, Model Set A, 2077 (old), 2072 (old)_
    - [2079 Section B [2+3]] Why query optimization is necessary? Illustrate on the choices of query execution plans.
    - [Model Set Section A] Why do we need query optimization in databases? Compare heuristic query optimization with cost-based query optimization.
    - [2077 (old) [4+2]] Discuss query optimization with suitable example. What is the importance of query optimization in database?
    - [2072 (old)] What are query optimization techniques? Explain.
- ★★★ **What is heuristic query optimization? Explain the heuristics with an example.** — _asked 4×: 2082 A, 2081 A, 2080 B, 2075 (old)_
    - [2082 Section A [2+8]] Discuss the reasons for converting SQL queries into relational algebra. What is meant by the term heuristic optimization? Discuss the main heuristics that are applied during query optimization with an example.
    - [2081 Group A [3+7]] Why do we need query optimization in databases? Explain heuristic query optimization with examples.
    - [2080 Section B [2+3]] Why query optimization is essential in databases? What is heuristic optimization?
    - [2075 (old) [1+2+3]] What is query processing? How is it different from query optimization? Discuss heuristic query optimization.
- ★ **What is query processing? How is it different from query optimization?** — _asked 2×: 2079 B, 2076 (old)_
    - [2079 Section B [5]] What is query processing? Differentiate query processing with query optimization.
    - [2076 (old) [1+2+3]] What is query processing? How is it different from query optimization? Discuss cost estimation for relational algebra expressions.
- ★ **What is a query tree? What are its uses in query processing?** — _asked 2×: 2081 B, Model Set B_
    - [2081 Group B [5]] What are the uses of query trees in query processing? Explain.
    - [Model Set Section B] What is query tree? Why do we need this tree in query processing?
- **Explain different steps in query processing** — _asked 1×: 2080 B_

### Cross-references (main topic is another unit, but this unit is involved)

- **State CAP theorem. What is meant by cost based query optimization?** — _asked 1×: 2082 B_ _(also Unit 4)_

<!-- past-questions-auto-section -->
