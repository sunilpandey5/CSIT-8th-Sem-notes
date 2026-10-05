# UNIT-4: Cloud Programming Models

> *Syllabus: 12 Hrs.* · Source: `pdf notes/CC-Unit-4.pdf` (6 pages, handwritten pages 25–30)

---

## # 1. Thread Programming *[Imp]*

A **thread** is a sequence of instructions that can be executed independently by a computer's central processing unit (CPU). A thread refers to a **lightweight unit of execution within a process**.

**Processes**, in turn, are instances of programs running on a computer. Each process has its own memory space and resources, and multiple processes can run concurrently on a computer system. **Threads share the same memory space and resources within a process.**

**Definition:** Thread programming is a technique that allows **multiple threads of execution to run concurrently within a single process**. In cloud programming, thread programming refers to the practice of utilizing threads within a program to achieve concurrency and parallelism. Thread programming involves creating and managing threads to perform parallel processing and improve performance, scalability, and responsiveness of cloud-based applications. It enables different parts of an application to execute simultaneously, allowing for efficient utilization of computing resources and faster completion of tasks.

### ⊛ How is thread programming done?  *(OR: lifecycle of a thread)*
**Ans:** Thread programming involves creating and managing multiple threads within a program to achieve concurrent execution of tasks. In general, thread programming is done as follows:

1. **Thread Creation:** Threads are typically created by the operating system or a thread management library provided by the programming language.
2. **Thread Synchronization:** Threads access shared resources, so thread synchronization mechanisms are required to prevent conflicts and ensure data integrity. Common synchronization techniques include **locks, mutexes, semaphores, and condition variables**.
3. **Thread Execution:** The scheduler determines the order and duration of execution for each thread based on factors such as priority, time slicing, and the availability of resources.
4. **Thread Communication:** This can be achieved through mechanisms such as shared memory, message passing etc.
5. **Thread Termination:** Threads can be terminated explicitly by the program or automatically by the operating system when they have completed their tasks.

---

## # 2. Task Programming *[Imp]*

Task programming is an approach to parallel programming where **tasks, rather than threads, are the fundamental unit of work**. Tasks represent individual units of work that can be executed independently and concurrently, allowing for efficient utilization of resources.

In task programming, we typically define tasks and their dependencies, and a **task scheduler** manages the execution of these tasks. The scheduler automatically determines the order of task execution based on their dependencies and the availability of resources. Following are the key concepts and steps involved in task programming:

1. **Task Definition:** Tasks represent discrete units of work that can be executed independently. Tasks can be defined using language-specific constructs or libraries that provide task parallelism support.
2. **Task Dependencies:** Tasks can have dependencies on other tasks. A task may need the output of another task as input before it can start its execution.
3. **Task Scheduler:** The task scheduler is responsible for managing the execution of tasks. It analyzes the task dependencies and schedules tasks for execution.

### Advantages:
- → No explicit threading; **tasks are created, not the threads**.
- → Schedules the tasks to the processors so that the code **scales to the number of available processors**.
- → Multiple algorithms written using the task programming model can run at the same time without significant performance impact.
- → Complex problems can be solved without requiring traditional synchronization tools such as mutexes and condition variables.
- → Task functions are simple.

---

## # 3. Map-Reduce Programming *[Imp]*

Map-reduce programming is a **model and framework used for processing and analyzing large-scale data sets in a distributed computing environment**, typically in the cloud. It was first introduced by **Google**, and has become popular for its ability to handle massive amounts of data efficiently.

In the MapReduce programming model, computations are divided into two main stages: the map stage and the reduce stage:

- **Map Stage:** In this stage, the input data is divided into smaller chunks and processed independently by multiple map tasks. Each map task applies a **map function** to the input data chunk and generates a set of **intermediate key-value pairs**.
- **Reduce Stage:** In this stage, the intermediate key-value pairs are processed by reduce tasks. Each reduce task applies a **reduce function** to the grouped intermediate data. The reduce function combines the values associated with each key, performing operations like aggregation, summarization, or generating the final output.

MapReduce is often used for large-scale data processing tasks like **batch processing, log analysis, web indexing, and data transformations**. It provides a scalable and fault-tolerant approach to big data processing. Various implementations of MapReduce exist, including **Apache Hadoop and Apache Spark**.

### Advantages of MapReduce:
- → It is **fault tolerant**, i.e., it can handle failure.
- → Each node sends status updates to the master node regularly.
- → MapReduce processes GBs of unstructured, huge quantities of data in a matter of minutes.
- → Scalable approach to big data processing.

---

## # Parallel Efficiency of Map-Reduce

Let us assume that the data produced after the map phase is **σ times the original data size D**, i.e., σD data (post-map). Further we assume that there are **P processors**. Assume **wD** is the useful work needed to be done.

Now after the map operation, each mapper writes **σD/P** data to its local disk.

  Overheads: σD/P

Next this data has to be read by each reducer before it can begin reduce operations, so each reducer has to read **σD/P²**, that is one P-th of the data from a particular mapper. Since there are P different reducers, the communication time that a reducer spends getting the data it requires from different mappers is σD/P,

  i.e. (σD/P²) × P = σD/P

Now, **Efficiency of Map-Reduce (E_MR)**:

```
                    wD                      1
  E_MR = ─────────────────────────  =  ──────────
          P ( wD/P  +  2c·σD/P )        1 + (2c/w)·σ
```

where **2σD/P** is the extra overhead and **c** is a constant.

**Scalable:** Efficiency approaches a value **independent of P** (it does not fall as P grows), and approaches 1 as the useful work per data item w grows.

**Word-count example:** If there are **n documents, m words, each occurring f times per document on average**, then D = nmf.
The map phase produces mP partial counts:

```
        mP       P                      1                 1
  σ = ─────  =  ───     and   E_MR = ─────────────  = ─────────
       nmf       nf                   1 + 2cP/(wnf)     1 + 2P/(nf)
```
→ here assuming w and c are the same.

Hence, we notice that efficiency is high when the ratio **n/P goes very large**, as expected for a parallel algorithm.

---

## # Enterprise Batch Processing using Map-Reduce *[Imp]*

The data generated by today's enterprises has been increasing at exponential rates in size. Bioinformatics applications mine databases containing terabytes of data. The transaction data of an e-commerce site may exceed millions per month. This volume of data is mined not only for billing purposes, but also to find events, trends, and patterns that help these firms provide better service.

With such a large data volume, it will be difficult for a single server — or node — to handle it. **MapReduce is a framework that lets users develop code that runs on numerous nodes without worrying about fault tolerance, dependability, synchronization, or availability.** **Batch processing** is a type of automated task that performs computations regularly. It executes the processing code on top of inputs known as a **batch**. The task will often read batch data from a database and save the results in the same or a separate database.

Batch processing is done with the cumulative transactions in a group; once batch processing has begun, **no user participation is necessary**. The batch processing mechanism processes the data blocks that have previously been stored over some time. **Apache Hadoop's MapReduce is the most widely used batch processing framework.** Hadoop's MapReduce framework data processing is shown below:

```
 Processing Data   Processing Data   Processing Data            Processing Data
   [ Day 1 ]         [ Day 2 ]         [ Day 3 ]   - - - - - ▶   [ Day N ]
       ↗                 ↗                                  ↗        ▲
 [ Day 1 ]         [ Day 2 ]   - - - - -   [ Day N-1 ]               └─ [ Time Log ]
 Input Data        Input Data              Input Data
```
*Fig: Data processing using Hadoop MapReduce.* (Each day's input data is processed in the next day's batch run.)

Batch processing is a way of **waiting and performing everything periodically**, such as at the end of a day, week, or month. Batch processing frameworks are great for handling exceedingly big datasets that need a substantial amount of computation.

---

## # Comparisons between Thread, Task and Map-Reduce *[Imp]*

| Feature | Thread | Task | MapReduce |
|---|---|---|---|
| Parallelism | Enables concurrent execution | Enables concurrent execution | Enables distributed execution |
| Communication | Shared memory | Message passing | Message passing |
| Synchronization | Requires explicit synchronization | Requires implicit synchronization | Requires implicit synchronization |
| Programming model | Low-level | High-level | High-level |
| Fault tolerance | No built-in fault tolerance | No built-in fault tolerance | Built-in fault tolerance |
| Scalability | Limited scalability | Moderate scalability | High scalability |
| Data processing | Suitable for small-scale tasks | Suitable for moderate-scale tasks | Suitable for large-scale tasks |
| Use cases | Multithreaded applications | Asynchronous programming | Big data processing |

### ⊛ What does parallel efficiency of map-reduce mean?
**Ans:** Parallel efficiency of MapReduce means the **effectiveness of utilizing computational resources and achieving speedup** when executing a MapReduce job on a distributed computing system. It measures how well the system scales and utilizes available resources to perform the required computation in parallel.

  **Parallel Efficiency = (Actual Speedup / Number of Processors) × 100**

Here, **speedup** represents the improvement in performance achieved by parallel execution compared to a sequential execution. A parallel efficiency of 100% indicates that parallel execution is utilizing all available resources effectively. However, in practice achieving 100% is challenging.

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2081) that maps to Unit 4: Cloud Programming Models._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★★ **What is MapReduce? Explain map, shuffle & sort and reduce with an example (+ enterprise batch processing).** — _asked 3×: 2081 A, 2082 A, Model Set A_
    - [2081 Section A [2+8]] What is Map Reduce? Using an example, discuss how Map function, shuffling, and sorting, and Reduce function work in Map Reduce.
    - [2082 Section A [3+7]] Differentiate task from thread. How the operations like map, shuffle & sort and reduce are executed in map reduce approach for solving problems? Illustrate with example.
    - [Model Set Section A] What is Map-Reduce Programming? Describe how enterprise batch processing is done using map-reduce.
- ★ **What is a thread? How is thread programming done, and how does a thread differ from a task?** — _asked 2×: 2080 A, Model Set B_
    - [2080 Section A] What is thread? Why multi-threading is used ? Describe how thread programming is done in cloud .
    - [Model Set Section B] How is a thread different from a task? How is thread programming done?
- **What is parallel efficiency of map-reduce means? Compare between thread, task and map-reduce.** — _asked 1×: 2079 A_

<!-- past-questions-auto-section -->
