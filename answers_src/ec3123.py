# Model answers for EC3123 / EC3239 (Operating Systems Principles).
# AI-generated study answers; not official marking schemes.
# Worked numerical answers (Gantt charts, placement, octal) were recomputed by hand and marked self-checked.
ANS = {}
STATUS = {}
ALIAS = {}
SC = "ai-generated-self-checked"

# ======================= Dec 2019 =======================
P = "ec3123-2019-12-16#"
ANS[P+"1(a)"] = r'''**Device manager**
- Monitors every device, channel and control unit in the system.
- Chooses the most efficient way to allocate devices (printers, ports, disk drives) to processes, using a scheduling policy.
- Allocates the device, starts its operation (through the device driver) and **de-allocates** it when the job is finished.
- Handles I/O requests, buffering, interrupts and device errors.

**Processor manager**
- Decides how to allocate the CPU (processor) among processes/jobs.
- Keeps track of the status of each process (ready, running, waiting) in process control blocks.
- The **job scheduler** admits jobs; the **process scheduler** selects which ready process runs next and for how long (e.g. time quantum).
- Allocates the CPU, performs context switches and reclaims the CPU when a process ends, is interrupted or must wait.'''

ANS[P+"1(b)"] = r'''- **Real-time systems** – operating systems that must respond to events **within strict time limits (deadlines)**. A late result is a wrong result. *Hard* real-time systems must never miss a deadline (e.g. aircraft control, car airbag, pacemaker); *soft* real-time systems tolerate an occasional delay (e.g. video streaming).
- **Embedded systems** – operating systems placed **inside a dedicated device** to perform a specific set of functions, usually with limited memory, CPU and power, and often no general user interface. Examples: OS in washing machines, smart TVs, routers, car engine controllers (e.g. embedded Linux, FreeRTOS).'''

ANS[P+"1(c)"] = r'''In the **shared memory model**, the cooperating processes establish a **region of memory that is shared** between them (normally created by one process and attached by the others with system calls).

- Processes exchange information by **reading and writing data directly in the shared region**; the kernel is only involved when the region is set up.
- It is therefore **fast** – no system call or copying is needed for every message – and suitable for large amounts of data.
- The processes themselves must **synchronise** access (e.g. using semaphores or mutexes) so that they do not write to the same location at the same time (race conditions).

```
 Process A ──write──►┌──────────────┐◄──read── Process B
                     │ shared memory│
                     └──────────────┘
                         Kernel
```'''

ANS[P+"1(d)(i)"] = r'''All processes arrive at time 0; time quantum = 10.

```
| P1 | P2 | P3 | P4 | P1 | P2 | P3 | P4 | P3 |
0    10   20   30   40   42   47   57   59   61
```
- Round 1: each process runs 10 units (P1 left 2, P2 left 5, P3 left 12, P4 left 2).
- Round 2: P1 runs 2 (ends 42), P2 runs 5 (ends 47), P3 runs 10 (left 2), P4 runs 2 (ends 59).
- Round 3: P3 runs its last 2 (ends 61).'''
STATUS[P+"1(d)(i)"] = SC

ANS[P+"1(d)(ii)"] = r'''Turnaround time = completion time − arrival time (arrival = 0):

| Process | Completion | Turnaround |
|---|---|---|
| P1 | 42 | 42 |
| P2 | 47 | 47 |
| P3 | 61 | 61 |
| P4 | 59 | 59 |

Average turnaround time = (42 + 47 + 61 + 59) / 4 = 209 / 4 = **52.25**'''
STATUS[P+"1(d)(ii)"] = SC

ANS[P+"1(e)"] = r'''**Dedicated devices** (e.g. a printer or tape drive) can be allocated to only **one job at a time** and are kept for the whole time the job is active.

A deadlock occurs when, for example:
- Job 1 is holding the **printer** and requests the **plotter**;
- Job 2 is holding the **plotter** and requests the **printer**.

Neither job can continue and neither will release the device it holds, so both wait forever. This is possible because the four deadlock conditions hold: **mutual exclusion** (device dedicated), **hold and wait**, **no preemption** (a printer cannot be taken away in the middle of a job) and **circular wait**.

The OS can prevent it by, e.g., requiring jobs to request all devices at once, ordering device requests, or using spooling (virtual devices) so a printer is no longer dedicated.'''

ANS[P+"2(a)"] = r'''**Fixed memory partitions (static partitions)**
- Main memory is divided into a number of partitions whose **sizes are set when the system starts** and do not change.
- Each partition holds one job; a job can only be loaded into a partition that is large enough.
- Simple to manage (a table records size, address and status of each partition).
- Disadvantage: **internal fragmentation** – unused space inside a partition is wasted; a job larger than the biggest partition cannot run.

**Variable (dynamic) memory partitions**
- Partitions are **created at load time to exactly the size each job requests**, so memory is allocated in contiguous blocks of variable size.
- No internal fragmentation and better initial use of memory.
- Disadvantage: as jobs finish, free holes of different sizes appear between jobs – **external fragmentation** – which requires allocation strategies (first-fit, best-fit) and **compaction**.'''

ANS[P+"2(b)"] = r'''First-fit puts each process in the **first partition (from the start) that is free and large enough**.

| Process | Placed in partition | Unused space (internal fragmentation) |
|---|---|---|
| 210 KB | 250 KB | 40 KB |
| 400 KB | 450 KB | 50 KB |
| 140 KB | 150 KB | 10 KB |
| 650 KB | 750 KB | 100 KB |

The 50 KB partition remains empty (too small for any process). All four processes are placed.

```
50KB [ free ] | 250KB [210K +40] | 150KB [140K +10] | 450KB [400K +50] | 750KB [650K +100]
```'''
STATUS[P+"2(b)"] = SC

ANS[P+"2(c)"] = r'''The **file system** is the part of the OS (the file manager) that controls how data is stored, named, organised, retrieved and protected on secondary storage.

**File concept**
- A file is a **named collection of related information** stored on secondary storage; it is the smallest unit of logical storage seen by the user.
- Files may contain programs or data (text, binary, executable), and are organised into **directories** (folders) in a hierarchical (tree) structure.

**File attributes** (kept in the directory entry / file control block)
- Name, identifier (internal number/inode), type, location on the device, size, protection (access permissions, owner/group), and time/date of creation, last modification and last access.

**File operations** (provided as system calls)
- **Create** – find space and make a directory entry.
- **Open / Close** – prepare a file for use and release it.
- **Read / Write** – transfer data using a file pointer.
- **Reposition (seek)** – move the file pointer.
- **Delete** – release space and remove the entry.
- **Truncate, rename, append, copy**.'''

ANS[P+"2(d)"] = r'''The **CPU issue** in an operating system is how to share one (or a few) processors among many processes efficiently and fairly. It involves:

- **Process scheduling** – deciding which ready process gets the CPU next and for how long (FCFS, SJF, Priority, Round Robin, SRTF), aiming for high CPU utilisation and throughput and low waiting, turnaround and response time.
- **Context switching** – saving and restoring process state (PCB) when the CPU changes process; this is overhead and should be minimised.
- **Multiprogramming / multitasking** – keeping the CPU busy while some processes wait for I/O.
- **Interrupt handling** and **preemption** – the CPU must respond to interrupts and timer events.
- **Synchronisation and deadlock** – concurrent processes competing for the CPU and other resources must be coordinated; starvation must be avoided.
- **Multiprocessor issues** – load balancing and processor affinity when more than one CPU exists.'''

ANS[P+"3(a)"] = r'''A non-networked operating system is modelled as a **pyramid**: the **User Command Interface** at the top, and four resource managers at the base. Each manager controls one category of resource, and all managers must work together.

```
                 ┌──────────────────────┐
                 │ User Command Interface│
                 └──────────┬───────────┘
        ┌──────────────┬────┴─────────┬──────────────┐
 ┌──────┴──────┐ ┌─────┴──────┐ ┌─────┴──────┐ ┌─────┴──────┐
 │  Processor  │ │  Memory    │ │  Device    │ │   File     │
 │  Manager    │ │  Manager   │ │  Manager   │ │  Manager   │
 └──────┬──────┘ └─────┬──────┘ └─────┬──────┘ └─────┬──────┘
     CPU(s)       Main memory     I/O devices     Files/dirs
        └──── all managers cooperate and communicate ────┘
```

| Manager | Resource category | Main tasks |
|---|---|---|
| Memory manager | Main memory (RAM) | Allocates/de-allocates memory, protects each job's space, tracks free space |
| Processor manager | CPU | Creates and schedules processes/jobs, allocates the CPU, handles context switches |
| Device manager | Printers, disks, ports, terminals | Allocates, starts and releases devices; handles I/O and interrupts |
| File manager | Files, directories, programs, data | Keeps track of files, enforces access rights, allocates and releases file space |

Each manager must (1) monitor its resources, (2) enforce a policy on who gets what and when, (3) allocate the resource, and (4) de-allocate (reclaim) it. The user interacts only through the command interface, which passes requests to the managers.'''

ANS[P+"3(b)"] = r'''In a distributed system, processes on different nodes have **no shared memory**, so all cooperation is done by **exchanging messages across the network**.

- **Message passing** – processes use `send` and `receive` primitives; messages may be blocking (synchronous) or non-blocking (asynchronous).
- **Remote Procedure Call (RPC)** – a process calls a procedure on a remote machine as if it were local; stubs pack (marshal) parameters into messages and unpack results. Remote Method Invocation (RMI) is the object version.
- **Client–server communication** – clients send requests to servers, which reply (request/reply protocol).
- **Group (multicast) communication** – one message is sent to a group of processes (e.g. for replicas).
- Communication uses **network protocols** (TCP/IP, layered OSI model) and must handle delays, lost messages, ordering and node failure.
- **Transparency** – the middleware/distributed OS hides location and communication details so users feel they are using a single machine.'''

ANS[P+"3(c)"] = r'''1. **Transparency** – the system should hide its distribution so it looks like a single computer: *access* transparency (local and remote resources accessed the same way), *location* transparency (users do not know where resources are), *migration*, *replication*, *concurrency* and *failure* transparency. Full transparency is hard because of network delay and failures.

2. **Reliability / fault tolerance** – with many nodes and links, some parts will fail. The system must detect failures, keep working (redundancy, replication of data and services, checkpoints and recovery) and keep replicas consistent. This differs from a single machine where a failure stops everything.

3. **Performance and scalability** – communication across a WAN is slow compared to computation, so the system must minimise messages, balance load among nodes, use caching, and continue to work well as the number of users and nodes grows (avoid centralised bottlenecks).

*(Other acceptable issues: security – authentication and secure communication over untrusted networks; flexibility; synchronisation – no global clock, so logical clocks and distributed mutual exclusion are needed.)*'''

ANS[P+"4(a)"] = r'''From the tree in Figure 1 (absolute paths shown):

| | Command |
|---|---|
| i | `ls /home/rita/timetable` |
| ii | `cd /home/simon/activity/FRun2019` |
| iii | `cd ..` *(the parent of FRun2019 is activity; or `cd /home/simon/activity`)* |
| iv | `cat /etc/default` |
| v | `cd /home/zulin` |

*Note: in Figure 1 `default` is drawn as a file inside /etc, so `cat` is used to view it.*'''

ANS[P+"4(b)"] = r'''| | Command |
|---|---|
| i | `cp /home/adira/exercise /tmp/class_exercise` |
| ii | `mv /home/syura/resource.txt /home/syura/my_agenda/` |
| iii | `rm EC3239_NameList` |
| iv | `mkdir ~/Sport ~/Healthy_info ~/Fans` |
| v | `ln member.conf hardlinkmember.conf` |
| vi | `groupadd RecreationClub` |
| vii | `userdel Mawar` *(the question says "a new user … from system", which reads as removing the user; if it means add: `useradd Mawar`)* |
| viii | `usermod -u 1443 Brown` |
| ix | `su - Farid` |
| x | `ls /sbin` |
| xi | `mv /home/juita/ingredients /tmp` |

Commands vi–viii change system accounts and need root (prefix with `sudo` on Ubuntu).'''

ANS[P+"4(c)"] = r'''Minimal changes (only the rights asked for), based on the listing:

| | Current | Command | Result |
|---|---|---|---|
| i | `-rw-rw----` assignment1.txt | `chmod u+x assignment1.txt` | `-rwxrw----` |
| ii | `-rwxrw----` quiz | `chmod g-rw quiz` | `-rwx------` |
| iii | `-rw-r--r--` convertNumber.c | `chmod g+w convertNumber.c` | `-rw-rw-r--` |
| iv | `-rw-rw-r--` convertNumber.c | `chmod o+wx convertNumber.c` | `-rw-rw-rwx` |
| v | `-rw-------` conf | `chmod u+x,go+r conf` | `-rwxr--r--` |
| vi | `-rwxr--r--` conf | `chmod g+w,o-r conf` | `-rwxrw----` |
| vii | owner firdaus | `chown janna classwork.sh` | owner janna |
| viii | `-rw-------` classwork.sh | `chmod g+r classwork.sh` | `-rw-r-----` |

*(The listing prints the file name as "conf."; the commands assume the file is named conf. `chown` needs root, e.g. `sudo chown janna classwork.sh`.)*'''
STATUS[P+"4(c)"] = SC

# ======================= Jan 2023 =======================
P = "ec3123-2023-01-11#"
ANS[P+"1(a)"] = r'''An **operating system (OS)** is the system software that **manages the computer's hardware and software resources** and **acts as an interface between the user and the hardware**.

- It controls and allocates the main resources: **processor (CPU), main memory, I/O devices and files**.
- It provides services to application programs (system calls) and a user interface (command line or GUI).
- It makes the computer **convenient** to use and uses resources **efficiently** and **securely**.

Examples: Windows, Linux (Ubuntu), macOS, Android.'''

ANS[P+"1(b)"] = r'''1. **Convenience** – make the computer easy to use by hiding hardware details; users and programs use simple commands, files and system calls instead of controlling hardware directly.
2. **Efficiency (resource management)** – allocate the CPU, memory, devices and files among users and processes so that resources are used efficiently and fairly (scheduling, memory management, spooling).
3. **Ability to evolve / protection and reliability** – the OS is designed so new hardware and services can be added without disrupting service, and it protects each component and user from others (memory protection, access control, error handling).

*(Each of the four managers – memory, processor, device and file – supports these aims by monitoring, allocating and de-allocating its resource.)*'''

ANS[P+"1(c)"] = r'''Every subsystem manager (memory, processor, device, file) must:

1. **Monitor its resources continuously** – keep track of each resource, its status (free/busy) and who is using it (e.g. memory tables, PCBs, device tables, directories).
2. **Enforce policies** – decide who gets which resource, when and how much (e.g. scheduling algorithm, allocation strategy, access rights).
3. **Allocate the resource** when it is appropriate to do so.
4. **De-allocate (reclaim) the resource** when it is no longer needed and make it available to others.

*(Any two, explained.)*'''

ANS[P+"1(d)"] = r'''The network manager controls two categories of resources so they can be shared safely:

1. **Hardware resources** – physical devices on the network that many users share, such as **network printers, file servers, storage drives, scanners and network links/bandwidth**. Example: several office PCs printing to one shared printer; the network manager queues jobs and checks permission.
2. **Software resources** – **shared files, folders, databases and application programs** stored on servers. Example: users accessing a shared folder on a file server, where the network manager authenticates users and enforces read/write permissions.'''

ANS[P+"2(a)"] = r'''1. **Shared memory model** – the processes set up a common memory region and communicate by reading and writing data in it. It is fast (the kernel is used only to create the region) but the processes must synchronise access, e.g. with semaphores.

2. **Message passing model** – processes exchange messages through the kernel with `send(destination, message)` and `receive(source, message)`. A communication link is established (direct or through mailboxes/ports). Easier to implement for small data and works between computers (distributed systems), but slower because each message needs a system call.

```
Shared memory:   A ─► [ shared region ] ◄─ B
Message passing: A ─► kernel (message queue) ─► B
```'''

ANS[P+"2(b)(i)"] = r'''Assumption: **non-preemptive** priority scheduling and a **smaller number = higher priority**.

P1 is the only process at time 0, so it runs to completion; then all others are waiting and are chosen by priority P3 (1), P2 (2), P4 (4), P5 (5).

```
|   P1   |     P3     |   P2   |  P4  | P5 |
0        20           45       60     70   75
```

*(If preemptive priority is used: P1 0–1, P2 1–2, P3 2–27, P2 27–41, P1 41–60, P4 60–70, P5 70–75.)*'''
STATUS[P+"2(b)(i)"] = SC

ANS[P+"2(b)(ii)"] = r'''Round Robin, quantum = 20 ms, processes join the ready queue in arrival order (P1, P2, P3, P4, P5).

```
|  P1  |  P2  |  P3  |  P4  | P5 | P3 |
0      20     35     55     65   70   75
```
- P1 (20) finishes at 20; P2 (15) finishes at 35.
- P3 runs 20 (5 left); P4 (10) finishes at 65; P5 (5) finishes at 70.
- P3 runs its last 5 and finishes at 75.'''
STATUS[P+"2(b)(ii)"] = SC

ANS[P+"2(b)(iii)"] = r'''Waiting time = completion − arrival − CPU time.

**Priority (non-preemptive)**

| Process | Completion | Waiting time |
|---|---|---|
| P1 | 20 | 20 − 0 − 20 = 0 |
| P2 | 60 | 60 − 1 − 15 = 44 |
| P3 | 45 | 45 − 2 − 25 = 18 |
| P4 | 70 | 70 − 3 − 10 = 57 |
| P5 | 75 | 75 − 4 − 5 = 66 |

Average = 185 / 5 = **37 ms**

**Round Robin (q = 20 ms)**

| Process | Completion | Waiting time |
|---|---|---|
| P1 | 20 | 0 |
| P2 | 35 | 35 − 1 − 15 = 19 |
| P3 | 75 | 75 − 2 − 25 = 48 |
| P4 | 65 | 65 − 3 − 10 = 52 |
| P5 | 70 | 70 − 4 − 5 = 61 |

Average = 180 / 5 = **36 ms**

*(With preemptive priority the waiting times are P1 40, P2 25, P3 0, P4 57, P5 66; average 37.6 ms.)*'''
STATUS[P+"2(b)(iii)"] = SC

ANS[P+"2(c)"] = r'''A deadlock can occur only if these conditions hold at the same time (any three explained):

1. **Mutual exclusion** – at least one resource can be used by only one process at a time (e.g. a printer); other requesting processes must wait.
2. **Hold and wait** – a process holds at least one resource while waiting to obtain additional resources held by other processes.
3. **No preemption** – a resource cannot be forcibly taken from a process; it is released only voluntarily when the process finishes with it.
4. **Circular wait** – a closed chain of processes exists in which each process waits for a resource held by the next process (P1 → P2 → … → Pn → P1).'''

ANS[P+"3(a)"] = r'''**Swapping** is a memory-management technique in which a process is **temporarily moved out of main memory to a backing store (disk)** – *swap out* – and later **brought back into memory** – *swap in* – to continue execution. It lets the total memory needed by all processes exceed physical memory and increases the degree of multiprogramming, at the cost of disk transfer time.'''

ANS[P+"3(b)"] = r'''**1. Internal fragmentation** – wasted space **inside** an allocated partition/block, because the block given to a process is larger than the process needs (occurs in fixed partitions and paging).

```
Partition 200 KB
┌───────────────────────┐
│ Process A  (170 KB)   │
├───────────────────────┤
│ unused 30 KB  ◄── internal fragmentation
└───────────────────────┘
```

**2. External fragmentation** – there is enough **total** free memory to satisfy a request, but it is split into small **non-contiguous holes between** allocated blocks, so no single hole is large enough (occurs in variable/dynamic partitions and segmentation).

```
┌────────┐
│ OS     │
├────────┤
│ P1     │
├────────┤
│ free 30K│  ◄┐
├────────┤    │
│ P2     │    │ total free = 30+40+20 = 90 KB,
├────────┤    │ but a new 60 KB process cannot be loaded
│ free 40K│  ◄┤ because no single hole is 60 KB
├────────┤    │
│ P3     │    │
├────────┤    │
│ free 20K│  ◄┘
└────────┘
```
Solution to external fragmentation: **compaction** or non-contiguous allocation (paging).'''

ANS[P+"3(c)"] = r'''**Problem 1: Slow memory access (every access needs two memory references)** – the page table is kept in main memory, so the CPU must first read the page table entry and then the actual data, doubling access time.
- *Solution 1:* **Translation Look-aside Buffer (TLB)** – a small, fast associative cache holding recently used page-table entries; on a TLB hit the frame number is found immediately.
- *Solution 2:* **Page-table base register / hardware registers** for small page tables, and keeping the page table in fast memory; good locality and larger pages also reduce misses.

**Problem 2: Large page tables (memory overhead)** – with a large logical address space (e.g. 32/64-bit) a single-level page table needs millions of entries for each process.
- *Solution 1:* **Hierarchical (multi-level) paging** – the page table itself is paged, so only the parts in use are kept in memory.
- *Solution 2:* **Hashed page tables** or **inverted page tables** – one entry per physical frame (inverted) or a hash on the page number, greatly reducing table size.

*(Internal fragmentation in the last page is another accepted problem – solved by choosing a suitable smaller page size or multiple page sizes.)*'''

ANS[P+"4(a)"] = r'''**i. Sequential file (sequential access)**
- Records are stored and processed **one after another in order** (often sorted by a key field).
- To reach record *n*, records 1 to *n−1* must be read first; the file pointer moves forward automatically after each read/write (`read next`, `write next`, `rewind`).
- Simple and efficient for batch processing where all records are processed (e.g. payroll, magnetic tape), but slow for finding a single record and for updates/insertions.

**ii. Indexed sequential file**
- Records are stored in sequential (key) order **plus an index** that holds key values and pointers to blocks of records.
- Supports both **sequential processing** and **direct (random) access**: the index is searched to find the block, then the block is searched sequentially.
- New records that do not fit go into an **overflow area**; the file must be reorganised periodically.
- Example: student records indexed by matric number – fast lookup of one student and also full listing in order.'''

ANS[P+"4(b)"] = r'''- **Character-oriented (character) devices** transfer data **one character (byte) at a time as a stream**; they are not addressable and do not support seek. Examples: **keyboard, mouse, serial port, printer**. When you type on a keyboard, each key press is sent as one character.

- **Block-oriented (block) devices** store and transfer data in **fixed-size blocks** (e.g. 512 bytes or 4 KB), each with its own address, so blocks can be **read or written independently (random access)**. Examples: **hard disk, SSD, USB flash drive, DVD**. The file system reads disk block 1000 directly without reading the earlier blocks.'''

ANS[P+"4(c)"] = r'''Typical duties of a clock driver:

1. **Maintain the time of day** – update the real-time clock/counter on every clock tick.
2. **Prevent processes from running longer than allowed** – decrement the current process's time quantum and trigger the scheduler when it reaches zero (supports Round Robin and preemption).
3. **Accounting for CPU usage** – record how much CPU time each process has used.
4. **Handle the `alarm` system call** – deliver signals/wake-ups to processes after a requested time.
5. **Provide watchdog timers** for parts of the system itself (e.g. to detect hardware that does not respond, or to turn off a disk motor).
6. **Profiling, monitoring and statistics gathering** – sample the program counter to build execution profiles.'''

ANS[P+"5(a)"] = r'''Any four of the following system files/directories:
1. `/etc/passwd` – user account information.
2. `/etc/shadow` – encrypted user passwords.
3. `/etc/group` – group definitions.
4. `/etc/fstab` – file systems mounted at boot.
5. `/etc/hosts` – host name to IP address mappings.
6. `/boot/vmlinuz` – the Linux kernel; also `/etc/sudoers`, `/etc/hostname`, `/var/log/syslog`.'''

ANS[P+"5(b)"] = r'''Starting in /home/ricky:

| | Command |
|---|---|
| i | `mkdir EC3123_Exercise EC3123_Assignment` |
| ii | `cd EC3123_Exercise` then `touch Exercise1 Exercise2` |
| iii | `rm Exercise1` |
| iv | `cd ..` then `rm -r EC3123_Exercise` |
| v | `ls -l EC3123_Assignment` |
| vi | `sudo useradd -m Yusma` |
| vii | `sudo passwd Yusma` |
| viii | `sudo groupadd -g 5100 SeniorGroup` |
| ix | `nano Reports.txt` *(type the text, Ctrl+O to save, Ctrl+X to exit; or `cat > Reports.txt`, type, then Ctrl+D)* |
| x | `ls /etc` |

*The question writes "Exercise 2" and "Exercise 1" with spaces; if the names really contain a space, quote them: `touch "Exercise 1" "Exercise 2"` and `rm "Exercise 1"`.*'''

ANS[P+"5(c)"] = r'''Octal digit = read (4) + write (2) + execute (1) for owner, group, others.

| | Permission | Command |
|---|---|---|
| i | rwxrwxrwx | `chmod 777 assignment` |
| ii | r-xr-xr-x | `chmod 555 assignment` |
| iii | r--r--r-- | `chmod 444 assignment` |
| iv | rwx------ | `chmod 700 assignment` |
| v | rw-r----- | `chmod 640 assignment` |
| vi | rwxrw-rw- | `chmod 766 assignment` |'''
STATUS[P+"5(c)"] = SC

# ======================= Sep 2023 =======================
P = "ec3123-2023-09-26#"
ANS[P+"1(a)"] = r'''The operating system works as the **manager of the computer's resources and the interface between the user and the hardware**:

1. When the computer starts, the **bootstrap loader** loads the OS kernel into memory.
2. The user gives commands through the **user interface** (command line or GUI) or programs make **system calls**.
3. The OS passes each request to the appropriate manager: the **processor manager** schedules processes on the CPU, the **memory manager** allocates memory, the **device manager** controls I/O devices through drivers, and the **file manager** stores and retrieves files.
4. Each manager **monitors** its resources, applies a **policy**, **allocates** the resource and **de-allocates** it afterwards, cooperating with the other managers.
5. The OS handles **interrupts** and errors and protects users and programs from each other, then returns results to the user.'''

ANS[P+"1(b)"] = r'''Resources of a networked operating system (any five):
1. Processor (CPU)
2. Main memory
3. I/O devices (shared printers, scanners, disks)
4. Files and data (shared folders, databases)
5. **Network** – communication links/bandwidth managed by the network manager
6. Application software shared across the network'''

ANS[P+"1(c)"] = r'''The OS performs these tasks for each system component (memory, processor, devices, files):

1. **Monitoring** – continuously keeps track of every resource and its status (who is using it, whether it is free).
2. **Enforcing policies / allocation** – decides which process gets the resource, when and for how long, and allocates it.
3. **De-allocation (reclaiming)** – releases the resource when the process finishes or no longer needs it, so it can be given to another process.

*(Also accepted: protection/security of resources and coordinating with the other managers.)*'''

ANS[P+"1(d)"] = r'''**Memory manager**
1. Keeps track of which parts of main memory are in use and by whom.
2. Allocates memory to processes when they request it.
3. Protects the memory space of each process (and of the OS) from others.
4. De-allocates (reclaims) memory when a process ends.

**Processor manager**
1. Creates processes and keeps their status in PCBs.
2. Decides which job is admitted (job scheduler) and which process gets the CPU (process scheduler).
3. Allocates the CPU and performs context switches.
4. Reclaims the CPU when a process finishes, waits or its time slice expires.

**Device manager**
1. Monitors every device, channel and control unit.
2. Chooses the most efficient way to allocate devices according to a scheduling policy.
3. Starts device operation through the device driver and handles interrupts.
4. De-allocates the device when the job finishes.

**File manager**
1. Keeps track of every file in the system (directories, location, attributes).
2. Enforces user access rights (who may read, write, execute).
3. Allocates the file (opens it) and storage space.
4. De-allocates the file (closes it) and frees space when deleted.'''

ANS[P+"2(a)"] = r'''1. **Long-term scheduler (job scheduler)** – selects jobs from the job pool on disk and **loads them into memory** (ready queue). It controls the **degree of multiprogramming** and tries to keep a good mix of I/O-bound and CPU-bound processes. It runs infrequently.

2. **Short-term scheduler (CPU / process scheduler)** – selects **which ready process will run next on the CPU** and allocates the CPU to it (using FCFS, SJF, priority, Round Robin…). It runs very frequently (every few milliseconds), so it must be fast.

3. **Medium-term scheduler** – temporarily **removes (swaps out) processes from memory** to reduce the degree of multiprogramming or free memory, and later **swaps them back in** to continue. It is used in time-sharing systems to improve the process mix.

```
Job pool ─(long-term)─► Ready queue ─(short-term)─► CPU
                 ▲                │
                 └─(medium-term: swap in / swap out)─┘
```'''

ANS[P+"2(b)(i)"] = r'''All processes arrive at time 0; smaller number = higher priority.
Order: P2 (1), P1 (2), P3 (3), P4 (4).

```
|   P2   |  P1  |    P3    |     P4     |
0        15     25         45           70
```'''
STATUS[P+"2(b)(i)"] = SC

ANS[P+"2(b)(ii)"] = r'''Round Robin, quantum = 8, order P1, P2, P3, P4.

```
| P1 | P2 | P3 | P4 | P1 | P2 | P3 | P4 | P3 | P4 | P4 |
0    8    16   24   32   34   41   49   57   61   69   70
```
- After round 1: P1 2 left, P2 7, P3 12, P4 17.
- Round 2: P1 ends 34, P2 ends 41, P3 → 4 left, P4 → 9 left.
- Round 3: P3 ends 61, P4 → 1 left (69); P4 ends 70.'''
STATUS[P+"2(b)(ii)"] = SC

ANS[P+"2(c)"] = r'''Turnaround time = completion − arrival (arrival = 0).

| Process | Priority | Round Robin (q = 8) |
|---|---|---|
| P1 | 25 | 34 |
| P2 | 15 | 41 |
| P3 | 45 | 61 |
| P4 | 70 | 70 |
| **Average** | 155/4 = **38.75** | 206/4 = **51.5** |'''
STATUS[P+"2(c)"] = SC

ANS[P+"2(d)"] = r'''1. **Responsiveness** – if one thread is blocked (e.g. waiting for I/O) or doing a long task, other threads of the same program keep running, so an interactive application (e.g. a web browser loading images while the user scrolls) stays responsive.
2. **Resource sharing and economy** – threads of a process share its code, data and open files, so they communicate easily and creating/switching threads is much cheaper than creating/switching processes.

*(Also: scalability – threads can run in parallel on multiple CPU cores.)*'''

ANS[P+"2(e)"] = r'''Figure 2 shows the **Dining Philosophers problem**: five philosophers sit around a table with five forks, one fork between each pair. A philosopher needs **both** the left and right forks to eat.

- **Starvation** occurs when a philosopher **waits indefinitely** because their neighbours keep getting the forks first. In the figure, **P2 is waiting for F1**, which is repeatedly used by a neighbour (P1), so P2 may never eat even though the system as a whole keeps working.
- If every philosopher picks up the left fork at the same time, all wait for the right fork forever – **deadlock**.
- Solutions: allow at most four philosophers to sit at once, pick up both forks only if both are free (in a critical section), use an asymmetric order (odd philosophers pick left first, even pick right first), or use a fair scheduling/aging rule so a waiting philosopher eventually gets priority.'''

ANS[P+"3(a)"] = r'''**Paging** is a non-contiguous memory-management scheme that lets a process's physical memory be scattered, avoiding external fragmentation.

**Implementation**
- **Physical memory** is divided into fixed-size blocks called **frames**; **logical memory** is divided into blocks of the same size called **pages** (e.g. 4 KB).
- When a process runs, its pages are loaded into any free frames.
- A **page table** for each process records which frame holds each page.
- The CPU generates a logical address = **page number (p) + offset (d)**. The page number indexes the page table to get the frame number (f); physical address = **f + d**.
- Hardware support: the page-table base register and a **TLB** to speed up translation.

```
logical addr [ p | d ] ──► page table [p] = f ──► physical addr [ f | d ]
```'''

ANS[P+"3(b)"] = r'''Shared pages: a **reentrant (read-only) code** – e.g. a text editor – is shared by three processes. Each process's page table maps the shared code pages to the **same frames**, while each has its own private data page.

```
 Process P1          Page table P1        Physical memory
 ┌────────┐           ┌───┐              frame
 │ ed 1   │──────────►│ 3 │              0 │        │
 │ ed 2   │──────────►│ 4 │              1 │ data 1 │
 │ ed 3   │──────────►│ 6 │              2 │ data 3 │
 │ data 1 │──────────►│ 1 │              3 │ ed 1   │ ◄─ shared
 └────────┘           └───┘              4 │ ed 2   │ ◄─ shared
 Process P2          Page table P2       5 │        │
 ┌────────┐           ┌───┐              6 │ ed 3   │ ◄─ shared
 │ ed 1   │──────────►│ 3 │              7 │ data 2 │
 │ ed 2   │──────────►│ 4 │              8 │        │
 │ ed 3   │──────────►│ 6 │
 │ data 2 │──────────►│ 7 │
 └────────┘           └───┘
 Process P3          Page table P3
 ┌────────┐           ┌───┐
 │ ed 1   │──────────►│ 3 │
 │ ed 2   │──────────►│ 4 │
 │ ed 3   │──────────►│ 6 │
 │ data 3 │──────────►│ 2 │
 └────────┘           └───┘
```
Only one copy of the editor code (frames 3, 4, 6) is kept in memory, saving space; each process keeps its own data page (frames 1, 7, 2).'''

ANS[P+"3(c)"] = r'''Hierarchical (tree) structure with each user's directory and files; permissions from Table 1 are shown in brackets (r = read, w = write, x = execute; "Owner Read Write Execute" = owner has rwx).

```
/
└── home
    ├── Sonia
    │   └── EC3122
    │       ├── File_1   (r)
    │       ├── File_2   (rw)
    │       ├── File_3   (rw)
    │       ├── File_4   (owner rwx)
    │       └── File_5   (rw)
    ├── Jaya
    │   └── EC3127
    │       ├── File_1   (rw)
    │       ├── File_2   (owner rwx)
    │       ├── File_3   (rw)
    │       ├── File_4   (r)
    │       └── File_5   (rw)
    └── Nisa
        └── EC3120
            ├── File_1   (owner rwx)
            ├── File_2   (r)
            ├── File_3   (owner rwx)
            ├── File_4   (r)
            └── File_5   (rw)
```
The root `/` is at the top, `/home` holds the three home directories (/home/Sonia, /home/Jaya, /home/Nisa), each contains one course directory and five files.'''

ANS[P+"4(a)"] = r'''- `pwd` – **print working directory**: shows the full path of the current directory.
- `whoami` – displays the **user name of the currently logged-in user**.
- `man login` – opens the **manual page** for the `login` command (its description and options).
- `sudo su –` – switches to the **root (superuser) account** with root's login environment, using sudo privileges.
- `rm -r` – **removes a directory and all its contents recursively** (files and subdirectories).'''

ANS[P+"4(b)"] = r'''| Permission | Octal | Command |
|---|---|---|
| rwx rwx rwx | 777 | `chmod 777 assignment` |
| rwx r-- r-- | 744 | `chmod 744 assignment` |
| rw- rw- rw- | 666 | `chmod 666 assignment` |
| rw- --- --- | 600 | `chmod 600 assignment` |
| rwx r-w --- | 760 | `chmod 760 assignment` |
| rwx --- --- | 700 | `chmod 700 assignment` |
| rwx rw- r-- | 764 | `chmod 764 assignment` |
| rw- rw- r-- | 664 | `chmod 664 assignment` |

*"r-w" is not a valid permission triple as printed (w cannot be in the execute position); it is read here as read + write = **rw- (6)**.*'''
STATUS[P+"4(b)"] = SC

ANS[P+"4(c)"] = r'''Current directory /home/wanashekin:

| | Command |
|---|---|
| i | `rmdir "EC2339_Final Examination" EC3123_Lab` |
| ii | `mkdir MyDiary` |
| iii | `touch MyDiary/Monthly_Activity` |
| iv | `echo "My assignment data" > My_Assignment` *(or `cat > My_Assignment`, type, Ctrl+D)* |
| v | `ls -l /home/wanashekin` |
| vi | `sudo useradd -m Maria` |
| vii | `sudo userdel -r Maria` |
| viii | `sudo groupadd -g 2100 Junior` |
| ix | `touch Event.txt` |
| x | `ls /tmp` |
| xi | `mv house3 house4 $HOME/projects/houses/doors/` |
| xii | `touch projects/house{1..9}` |

*The first directory name contains a space, so it must be quoted.*'''

# ======================= May 2024 (repeated Nov 2025) =======================
P = "ec3123-2024-05-13#"
ANS[P+"1(a)"] = r'''Dynamic memory allocation strategies choose a free hole for a process of size *n*:

1. **First-fit** – allocate the **first hole that is big enough**, searching from the beginning (or from where the last search ended). Fast; may leave small holes at the start of memory.
2. **Best-fit** – allocate the **smallest hole that is big enough**; the whole list must be searched. Produces the smallest leftover hole.
3. **Worst-fit** – allocate the **largest hole**; the whole list must be searched. Leaves the largest leftover hole, which may still be useful.

*(Next-fit is a variant of first-fit.)*'''

ANS[P+"1(b)"] = r'''**Single-partition allocation** – memory is divided into two parts: the **operating system** (usually low memory) and **one user process**. A relocation (base) register and a limit register protect the OS. Only one job runs at a time.

```
┌──────────────────┐ 0
│ Operating system │
├──────────────────┤ ◄─ relocation/base register
│                  │
│  User process    │
│                  │
├──────────────────┤ ◄─ limit
│  unused          │
└──────────────────┘ max
```

**Multiple-partition allocation** – user memory is divided into **several partitions**, each holding one process, so several processes are in memory at once (multiprogramming). Partitions can be **fixed** (equal or unequal sizes set at start-up) or **variable** (created to the exact size of each process, leaving holes when processes leave).

```
 Fixed partitions          Variable partitions
┌────────────┐            ┌────────────┐
│ OS         │            │ OS         │
├────────────┤            ├────────────┤
│ P1 (100K)  │            │ P1         │
├────────────┤            ├────────────┤
│ P2 (200K)  │            │ hole       │
├────────────┤            ├────────────┤
│ P3 (300K)  │            │ P2         │
├────────────┤            ├────────────┤
│ free(400K) │            │ P3         │
└────────────┘            ├────────────┤
                          │ hole       │
                          └────────────┘
```
Fixed partitions suffer internal fragmentation; variable partitions suffer external fragmentation.'''

ANS[P+"1(c)"] = r'''**Memory compaction** moves allocated processes together (relocates them) so that all the scattered free holes are combined into **one large contiguous free block**, removing external fragmentation. It requires dynamic relocation (addresses adjusted at run time).

```
   Before compaction            After compaction
 ┌─────────────┐ 0           ┌─────────────┐ 0
 │ OS   (100K) │             │ OS   (100K) │
 ├─────────────┤             ├─────────────┤
 │ P1   (200K) │             │ P1   (200K) │
 ├─────────────┤             ├─────────────┤
 │ free (100K) │   ───►      │ P2   (300K) │
 ├─────────────┤             ├─────────────┤
 │ P2   (300K) │             │ P3   (150K) │
 ├─────────────┤             ├─────────────┤
 │ free (150K) │             │             │
 ├─────────────┤             │ free (350K) │
 │ P3   (150K) │             │  one block  │
 ├─────────────┤             │             │
 │ free (100K) │             └─────────────┘
 └─────────────┘
 free = 100+150+100 = 350K   free = 350K contiguous
 (a 300K job cannot fit)     (a 300K job now fits)
```
Disadvantage: compaction costs CPU time because processes must be copied, so the system pauses while it is done.'''

ANS[P+"2(a)"] = r'''SRTF is the **preemptive** version of Shortest Job First:

1. Place arriving processes in the ready queue with their burst (remaining) time.
2. At time 0 (or whenever the CPU is free), select the process with the **shortest remaining burst time** and run it.
3. **Each time a new process arrives**, compare its burst time with the **remaining time** of the running process.
4. If the new process's time is shorter, **preempt** the running process (put it back in the ready queue with its remaining time) and run the new one; otherwise continue.
5. When a process finishes, select the ready process with the shortest remaining time (ties broken by arrival/FCFS).
6. Repeat until all processes complete, then draw the Gantt chart and calculate completion, turnaround (completion − arrival) and waiting (turnaround − burst) times.'''

ANS[P+"2(b)(i)"] = r'''SRTF (shortest remaining time first):
- t = 0: only P1 (3) → run P1.
- t = 1: P2 arrives (5); P1 has 2 left → P1 continues.
- t = 2: P3 arrives (2); P1 has 1 left → P1 continues and finishes at 3.
- t = 3: P3 (2) is shorter than P2 (5) → P3 runs 3–5.
- t = 5: P2 runs 5–10.

```
|   P1   |  P3  |      P2      |
0        3      5              10
```'''
STATUS[P+"2(b)(i)"] = SC

ANS[P+"2(b)(ii)"] = r'''| Process | Arrival | Burst | Completion | Turnaround (C − A) | Waiting (TAT − B) |
|---|---|---|---|---|---|
| P1 | 0 | 3 | 3 | 3 | 0 |
| P2 | 1 | 5 | 10 | 9 | 4 |
| P3 | 2 | 2 | 5 | 3 | 1 |

- Average turnaround time = (3 + 9 + 3) / 3 = 15 / 3 = **5**
- Average waiting time = (0 + 4 + 1) / 3 = 5 / 3 ≈ **1.67**'''
STATUS[P+"2(b)(ii)"] = SC

ANS[P+"3(a)"] = r'''A **deadlock** is a situation in which a set of processes are **permanently blocked** because each process is holding a resource and waiting for another resource held by another process in the set; none can proceed.

**How it happens:** processes compete for limited non-sharable resources. For example, P1 holds resource R1 and requests R2, while P2 holds R2 and requests R1. Each waits for the other to release, and since resources cannot be taken away, both wait forever. It happens when mutual exclusion, hold and wait, no preemption and circular wait occur together.

```
 P1 ──holds──► R1      P1 ──waits for──► R2
 P2 ──holds──► R2      P2 ──waits for──► R1   (circular wait)
```'''

ANS[P+"3(b)"] = r'''All four conditions must hold **simultaneously** for a deadlock (Coffman conditions):

1. **Mutual exclusion** – at least one resource is **non-sharable**: only one process can use it at a time (e.g. a printer, a file being written). Any other process requesting it must wait until it is released.

2. **Hold and wait** – a process is **holding at least one resource** and **waiting to acquire additional resources** that are currently held by other processes.

3. **No preemption** – resources **cannot be forcibly taken away** from a process; a resource is released only voluntarily by the process holding it after it has completed its task.

4. **Circular wait** – there is a **circular chain** of processes {P0, P1, …, Pn} such that P0 waits for a resource held by P1, P1 waits for P2, …, and Pn waits for a resource held by P0.

```
 P0 ──waits for R held by──► P1
  ▲                           │
  │                    waits for R held by
  │                           ▼
  └──waits for R held by──── P2
```'''

ANS[P+"3(c)"] = r'''1. **Deadlock prevention** – design the system so that **at least one of the four necessary conditions can never hold**: e.g. make resources sharable (spooling), require a process to request all resources at once (no hold and wait), allow preemption of resources, or impose a total ordering of resource types so requests are made in increasing order (no circular wait). Safe but may reduce resource utilisation.

2. **Deadlock avoidance** – the OS uses advance information about each process's **maximum resource needs** and grants a request only if the system stays in a **safe state**. Example: the **Banker's algorithm** and the resource-allocation-graph algorithm.

3. **Deadlock detection and recovery** – allow deadlocks to occur, **periodically run a detection algorithm** (e.g. wait-for graph) and then **recover** by terminating one or more deadlocked processes, or preempting resources and rolling processes back.

*(A fourth approach, ignoring the problem – the "ostrich algorithm" – is used by many general-purpose OSs.)*'''

ANS[P+"4(a)(i)"] = r'''```
mkdir University
```'''
ANS[P+"4(a)(ii)"] = r'''```
rm -r Student
```
*(`rm -rf Student` also forces removal without prompts. `rmdir` cannot be used because the folder is not empty.)*'''

ANS[P+"4(b)(i)"] = r'''```
sudo groupadd -g 3000 UIUX
sudo groupadd -g 4000 Programmer
sudo groupadd -g 5000 Marketing
```
Marketing appears twice in Table 2 but the group is created only once.'''

ANS[P+"4(b)(ii)"] = r'''`-u` sets the user ID, `-g` the primary group, `-m` creates the home directory:

```
sudo useradd -m -u 3001 -g UIUX David
sudo useradd -m -u 4001 -g Programmer Lim
sudo useradd -m -u 5001 -g Marketing Husin
sudo useradd -m -u 5002 -g Marketing Edry
```
*(The group ID can be given instead of the name, e.g. `-g 3000`. Optionally set passwords with `sudo passwd David`, etc.)*'''

ANS[P+"4(c)(i)"] = r'''`library` has permission **`-rw-r--r--` (644)**: it is a regular file; the owner (root) can read and write, the group can read, and others can read. It can be viewed with `ls -l library`.'''

ANS[P+"4(c)(ii)"] = r'''```
chmod 666 library
```
*(equivalent: `chmod a+rw library` / `chmod ugo+rw library`) → `-rw-rw-rw-`*'''

ANS[P+"4(c)(iii)"] = r'''```
sudo chown John library
```
*(The file is owned by root, so root privileges are needed.)*'''

# ======================= Sep 2024 =======================
P = "ec3123-2024-09-27#"
ANS[P+"1(a)"] = r'''The primary function of an operating system is to **manage the computer's hardware and software resources (CPU, memory, devices and files) and provide an interface between the user/applications and the hardware**, so the computer is convenient and efficient to use.'''

ANS[P+"1(b)"] = r'''```
                    ┌────────────────────────┐
                    │ User Command Interface │
                    └───────────┬────────────┘
       ┌───────────────┬────────┴───────┬────────────────┐
┌──────┴───────┐ ┌─────┴──────┐ ┌───────┴─────┐ ┌────────┴─────┐
│ Memory       │ │ Processor  │ │ Device      │ │ File         │
│ Manager      │ │ Manager    │ │ Manager     │ │ Manager      │
├──────────────┤ ├────────────┤ ├─────────────┤ ├──────────────┤
│ allocates &  │ │ creates &  │ │ allocates,  │ │ tracks files,│
│ frees main   │ │ schedules  │ │ starts and  │ │ enforces     │
│ memory,      │ │ processes, │ │ releases    │ │ access rights│
│ protects     │ │ allocates  │ │ I/O devices │ │ opens/closes │
│ each job     │ │ the CPU    │ │ via drivers │ │ files        │
└──────┬───────┘ └─────┬──────┘ └──────┬──────┘ └───────┬──────┘
       └───────── managers cooperate with each other ───┘
```
Each manager **monitors** its resource, **enforces policies**, **allocates** it and **de-allocates** it. The user communicates with all of them through the command interface.'''

ANS[P+"1(c)"] = r'''The four managers cannot work alone; every user request involves several of them. For example, when a user runs a program:

1. The **file manager** checks the user's access rights and locates the program file, and the **device manager** reads it from the disk drive.
2. The **memory manager** checks that there is enough free memory and allocates space, then the program is loaded into memory.
3. The **processor manager** creates a process (PCB), places it in the ready queue and allocates the CPU to it.
4. When the program needs I/O (e.g. printing or reading a file), the processor manager moves it to the waiting state; the **device manager** performs the I/O and signals completion with an interrupt; the **file manager** handles file reads/writes.
5. When the program ends, each manager **de-allocates** its resource: memory is freed, files are closed, devices released and the CPU given to another process.

So the managers continually **exchange information and requests**, and the OS coordinates them so resources are used safely and efficiently.'''

ANS[P+"1(d)"] = r'''1. Batch operating system
2. Time-sharing (multitasking/interactive) operating system
3. Real-time operating system
4. Distributed operating system
5. Network operating system

*(Also: embedded OS, mobile OS, multiprocessing OS, single-user/multi-user OS.)*'''

ANS[P+"2(a)"] = r'''Five-state process model:

```
                                    interrupt (time-out)
   ┌─────┐ admitted ┌───────┐ ◄─────────────────── ┌─────────┐  exit  ┌────────────┐
   │ New │ ───────► │ Ready │                      │ Running │ ─────► │ Terminated │
   └─────┘          └───────┘ ───────────────────► └─────────┘        └────────────┘
                        ▲      scheduler dispatch       │
                        │                               │ I/O or event wait
                        │         ┌─────────┐           │
                        └──────── │ Waiting │ ◄─────────┘
             I/O or event         │(Blocked)│
             completion           └─────────┘
```'''

ANS[P+"2(b)"] = r'''1. **New → Ready (admitted)** – the process has been created (PCB built, memory allocated) and the long-term scheduler admits it into the ready queue.
2. **Ready → Running (scheduler dispatch)** – the short-term scheduler selects the process and the CPU is allocated to it.
3. **Running → Ready (interrupt / time-out)** – the process's time quantum expires or a higher-priority process arrives, so it is preempted and returns to the ready queue.
4. **Running → Waiting (I/O or event wait)** – the process requests I/O or waits for an event (e.g. reading a file, waiting for a signal) and cannot continue until it completes.
5. **Waiting → Ready (I/O or event completion)** – the I/O finishes or the event occurs (signalled by an interrupt), so the process is ready to run again; it must wait for the CPU.
6. **Running → Terminated (exit)** – the process finishes execution or is killed; the OS releases its resources and removes its PCB.'''

ANS[P+"2(c)"] = r'''A **parent process** creates **child processes**, which can create further children, forming a **process tree**. In UNIX/Linux the parent calls `fork()`; the child may call `exec()` to load a new program; the parent calls `wait()` until the child calls `exit()`.

```
              ┌────────────────┐
              │ Parent process │
              └───────┬────────┘
                      │ fork()
          ┌───────────┴────────────┐
          ▼                        ▼
 ┌─────────────────┐      ┌──────────────────┐
 │ Parent continues│      │  Child process   │
 │ wait()          │      │  exec() new prog │
 └────────┬────────┘      └────────┬─────────┘
          │                        │ exit()
          └────── resumes ◄────────┘
```
Example tree: `init/systemd` → `login` → `bash` → `ls`.'''

ANS[P+"3(a)"] = r'''```
           Main memory                         Backing store (disk)
     ┌────────────────────┐
     │ Operating system   │
     ├────────────────────┤      (1) swap out     ┌──────────────┐
     │ Process P1         │ ────────────────────► │  Process P1  │
     ├────────────────────┤                       │              │
     │ User space         │      (2) swap in      │  Process P2  │
     │ (P2 loaded here)   │ ◄──────────────────── │              │
     └────────────────────┘                       └──────────────┘
```
Steps:
1. Memory is needed (e.g. a higher-priority process arrives or P1 is blocked), so the medium-term scheduler **swaps out** P1 – its memory image is copied to the backing store.
2. The freed space is used to **swap in** another process, P2, from the backing store.
3. Later P1 is **swapped back in** (possibly to a different location if dynamic relocation is used) and continues executing from where it stopped.

The **backing store** is a fast disk large enough to hold copies of all memory images; the main cost of swapping is the **transfer time**.'''

ANS[P+"3(b)"] = r'''Paging allows a process's physical address space to be **non-contiguous**, so a process can be loaded into any free frames. This **eliminates external fragmentation**, removes the need for compaction and makes memory allocation simple and efficient.'''

ANS[P+"3(c)"] = r'''Paging divides **physical memory into fixed-size blocks called frames** and **logical memory into blocks of the same size called pages** (e.g. 4 KB). Pages of a process are loaded into any available frames, and a page table maps each page number to a frame number.'''

ANS[P+"3(d)"] = r'''```
 Logical memory     Page table          Physical memory
                    page → frame        frame
 ┌────────┐         ┌───┬───┐           0 ┌────────┐
 │ page 0 │ 0       │ 0 │ 1 │           1 │ page 0 │
 ├────────┤         ├───┼───┤           2 │        │
 │ page 1 │ 1       │ 1 │ 4 │           3 │ page 2 │
 ├────────┤         ├───┼───┤           4 │ page 1 │
 │ page 2 │ 2       │ 2 │ 3 │           5 │        │
 ├────────┤         ├───┼───┤           6 │        │
 │ page 3 │ 3       │ 3 │ 7 │           7 │ page 3 │
 └────────┘         └───┴───┘             └────────┘

 CPU ─► logical address [ p | d ] ─► page table[p] = f ─► physical address [ f | d ]
```
The page number **p** indexes the page table to find frame **f**; the offset **d** is unchanged. Pages that are adjacent in logical memory can be in non-adjacent frames.'''

ANS[P+"3(e)"] = r'''In segmentation a program is divided into logical units (segments), such as:
1. Main program (code)
2. Procedures / functions (subroutines)
3. Global variables / data
4. Stack
5. Symbol table

*(Also: local variables, heap, arrays, common blocks, libraries.)*'''

ANS[P+"4(a)"] = r'''Layers of the I/O software system (top to bottom):

```
 ┌───────────────────────────────────────┐
 │ User-level I/O software               │  ◄─ user space
 │ (library calls e.g. printf, spooling) │
 ├───────────────────────────────────────┤
 │ Device-independent OS software        │
 ├───────────────────────────────────────┤  ◄─ kernel
 │ Device drivers                        │
 ├───────────────────────────────────────┤
 │ Interrupt handlers                    │
 ├───────────────────────────────────────┤
 │ Hardware (devices and controllers)    │
 └───────────────────────────────────────┘
   I/O request flows down ↓   I/O reply flows up ↑
```'''

ANS[P+"4(b)"] = r'''1. **User-level I/O software** – I/O library procedures linked with user programs (e.g. `printf`, `scanf`, `read`) that format data and make system calls; also **spooling** daemons (e.g. printer spooler) that let users share dedicated devices.
2. **Device-independent OS software** – performs functions common to all devices: uniform interface for drivers, **device naming**, **protection** (access rights), **buffering**, **error reporting**, allocating and releasing dedicated devices, and providing a device-independent block size.
3. **Device drivers** – device-specific code that understands one type of device controller; it translates abstract requests ("read block n") into controller commands, issues them, checks errors and returns the data.
4. **Interrupt handlers** – when the I/O completes, the device raises an interrupt; the handler saves state, informs the driver (e.g. unblocks it with a semaphore/signal) and lets the waiting process continue.
5. **Hardware** – the device controller and device carry out the actual operation and signal completion.'''

ANS[P+"4(c)"] = r'''1. **Name** – the human-readable file name.
2. **Identifier** – a unique number (e.g. inode number) used by the file system.
3. **Type** – e.g. text, executable, directory.
4. **Location** – pointer to the device and blocks where the file is stored.
5. **Size** – current size in bytes/blocks.

*(Also: protection/permissions, owner, time and date of creation/modification/last access.)*'''

# ======================= Jun 2025 (reworded Feb 2026) =======================
P = "ec3123-2025-06-02#"
ANS[P+"1(a)"] = r'''| Program | Process |
|---|---|
| A **passive** entity – a set of instructions stored in a file on disk. | An **active** entity – a program **in execution**. |
| Has **no resources** allocated while stored; it needs only storage space. | Needs and holds **resources**: CPU time, memory, open files, I/O devices. |
| Exists permanently until deleted (**long lifetime**). | Has a **limited lifetime** – created when the program starts and ends when it terminates. |
| Has no state. | Has a **state** (new, ready, running, waiting, terminated) and a **PCB** (program counter, registers). |

One program can give rise to **several processes** (e.g. two users running the same editor).'''

ANS[P+"1(b)"] = r'''1. **New** – the process is being created: the OS builds its PCB and allocates initial resources.
2. **Ready** – the process is in main memory, has everything it needs, and is **waiting to be assigned the CPU** by the scheduler.
3. **Running** – the process's instructions are **being executed on the CPU** (one process per CPU core at a time).
4. **Waiting (Blocked)** – the process cannot continue until some **event occurs**, such as I/O completion or a signal; it does not use the CPU.
5. **Terminated** – the process has **finished execution** (or been killed); the OS releases its resources and deletes its PCB.

```
New ─admit─► Ready ─dispatch─► Running ─exit─► Terminated
              ▲ ▲                │   │
              │ └──── time-out ──┘   │ I/O / event wait
              │                      ▼
              └──── I/O done ──── Waiting
```'''

ANS[P+"1(c)"] = r'''Process creation in UNIX/Linux using system calls:

```
            ┌──────────────────┐
            │  Parent process  │
            └────────┬─────────┘
                     │ 1. fork()
          ┌──────────┴──────────┐
          ▼                     ▼
 ┌──────────────────┐   ┌──────────────────┐
 │ Parent           │   │ Child (fork = 0) │
 │ (fork = child's  │   │ copy of parent   │
 │  PID)            │   │ 2. exec()        │
 │ 3. wait()        │   │ loads new program│
 └────────┬─────────┘   └────────┬─────────┘
          │                      │ 4. exit()
          │ ◄─── child status ───┘
          ▼
 ┌──────────────────┐
 │ Parent resumes   │
 └──────────────────┘
```
1. **fork()** creates a child that is a duplicate of the parent; it returns the child's PID to the parent and 0 to the child.
2. **exec()** (e.g. `execlp`) replaces the child's memory image with a new program.
3. **wait()** makes the parent wait for the child to finish.
4. **exit()** terminates the child and returns its status to the parent, which then continues.'''

ANS[P+"1(d)"] = r'''**Multithreading** is the ability of a process (and the operating system) to have **multiple threads of execution within a single process**. The threads share the process's code, data and resources but each has its own program counter, registers and stack, so tasks can run concurrently (or in parallel on multi-core CPUs).'''

ANS[P+"2(a)"] = r'''- **Static memory allocation** – memory is allocated **at compile/load time, before the program runs**; the size is fixed and cannot change during execution, and it is released only when the program ends (e.g. global and static variables, fixed partitions). Simple and fast, but can waste memory.
- **Dynamic memory allocation** – memory is allocated **at run time, as needed**, and can be released when no longer needed (e.g. `malloc`/`free`, `new`/`delete`, the heap; variable partitions with first-fit/best-fit/worst-fit). Uses memory more flexibly but is more complex and can cause fragmentation.'''

ANS[P+"2(b)"] = r'''```
           Main memory                          Backing store (disk)
     ┌────────────────────┐
     │ Operating system   │
     ├────────────────────┤     (1) swap out      ┌──────────────┐
     │ Process P1         │ ─────────────────────►│  Process P1  │
     ├────────────────────┤                       │              │
     │ User space         │     (2) swap in       │  Process P2  │
     │                    │ ◄─────────────────────│              │
     └────────────────────┘                       └──────────────┘
```
- **Swap out:** when memory is needed, a process that is blocked or of lower priority (P1) is copied from main memory to the backing store.
- **Swap in:** another process (P2) is brought from the backing store into the freed memory and executed.
- P1 is later swapped back in to continue. The backing store must be a fast disk large enough for the swapped images; swapping increases the degree of multiprogramming but costs transfer time (context-switch time rises).'''

ANS[P+"2(b′)"] = r'''**Single-partition allocation** – one user process at a time; memory holds the OS and a single user partition protected by relocation and limit registers.

```
┌──────────────────┐
│ Operating system │
├──────────────────┤ ◄─ relocation register
│ User process     │
│ (one job only)   │
├──────────────────┤ ◄─ limit register
│ unused           │
└──────────────────┘
```

**Multiple-partition allocation** – user memory is split into several partitions, one process per partition, allowing multiprogramming. Partitions may be fixed (sizes set at start-up) or variable (sized to each process).

```
┌──────────────────┐
│ Operating system │
├──────────────────┤
│ Partition 1: P1  │
├──────────────────┤
│ Partition 2: P2  │
├──────────────────┤
│ Partition 3: free│
├──────────────────┤
│ Partition 4: P3  │
└──────────────────┘
```
Single partition wastes memory when the job is small and allows no multiprogramming; multiple partitions improve CPU and memory use but cause internal (fixed) or external (variable) fragmentation.'''

ANS[P+"2(c)"] = r'''Typical segments of a program's logical address space:
1. Main program (code segment)
2. Procedures / functions
3. Global variables (data segment)
4. Stack
5. Symbol table

*(Also: heap, local variables, arrays, libraries.)*'''

ANS[P+"3(a)"] = r'''Goals of I/O software:
1. **Device independence** – programs can access any device (disk, USB, DVD) without being changed for each device type.
2. **Uniform naming** – files and devices are named in the same way (e.g. a path), independent of the device.
3. **Error handling** – errors should be handled as close to the hardware as possible (controller, driver) and hidden from users where possible.
4. **Synchronous vs asynchronous transfers** – most hardware is interrupt-driven (asynchronous), but the OS makes operations look blocking (synchronous) to programs, which is easier to program.
5. **Buffering** – data is held temporarily to match speeds and sizes between devices and memory.
6. **Sharable vs dedicated devices** – support shared devices (disks) and dedicated ones (printers) without problems such as deadlock.'''

ANS[P+"3(b)"] = r'''Layered structure of I/O software (top to bottom):
1. User-level I/O software (libraries, spooling)
2. Device-independent operating system software
3. Device drivers
4. Interrupt handlers
5. Hardware (device controllers and devices)'''

ANS[P+"3(c)"] = r'''In memory-mapped I/O with a **single bus**, the CPU, memory and all device controllers share one bus; device registers are given addresses in the memory address space, so the CPU uses ordinary memory instructions to access them.

```
 ┌───────┐      ┌──────────┐      ┌───────────────┐  ┌───────────────┐
 │  CPU  │      │  Memory  │      │ I/O controller│  │ I/O controller│
 └───┬───┘      └────┬─────┘      │    (disk)     │  │  (keyboard)   │
     │               │            └──────┬────────┘  └──────┬────────┘
═════╧═══════════════╧═══════════════════╧══════════════════╧════════
          Single bus (address + data + control lines)
   All addresses go on this bus; memory and devices each respond
   to their own address range.
```'''

ANS[P+"3(d)"] = r'''In a **dual-bus** memory architecture, a dedicated **high-bandwidth memory bus** connects the CPU and memory, and a separate (slower) **I/O bus** connects the I/O devices. The CPU first sends an address on the memory bus; if memory does not respond, it is tried on the I/O bus (or addresses are filtered by a bridge).

```
 ┌───────┐   high-bandwidth memory bus   ┌──────────┐
 │  CPU  │═══════════════════════════════│  Memory  │
 └───┬───┘                               └──────────┘
     │ (bridge)
═════╧════════════════════════════════════════════════
     I/O bus     │                 │                │
          ┌──────┴─────┐   ┌───────┴────┐   ┌───────┴────┐
          │ Disk ctrl  │   │ Keyboard   │   │ Printer    │
          └────────────┘   └────────────┘   └────────────┘
```
Advantage: memory traffic is not slowed by slow I/O devices.'''

ANS[P+"3(e)"] = r'''Human-readable devices (used to communicate with the user):
1. Keyboard (and mouse)
2. Monitor / display screen *(also printer)*'''

ANS[P+"4(a)(i)"] = r'''```
mkdir Computing
```'''
ANS[P+"4(a)(ii)"] = r'''```
rm -r Department
```
*(`rm -rf Department` forces removal without prompts; `rmdir` only removes empty directories.)*'''

ANS[P+"4(b)(i)"] = r'''```
sudo groupadd -g 3000 Designer
sudo groupadd -g 4000 Programmer
sudo groupadd -g 5000 Administrator
sudo groupadd -g 6000 Finance
```
Administrator and Finance each appear twice in Table 1 but are created once.'''

ANS[P+"4(b)(ii)"] = r'''```
sudo useradd -m -u 3001 -g Designer Jeff
sudo useradd -m -u 4001 -g Programmer Lim
sudo useradd -m -u 5001 -g Administrator Hamse
sudo useradd -m -u 5002 -g Administrator Remy
sudo useradd -m -u 6001 -g Finance Mary
sudo useradd -m -u 6002 -g Finance Nani
```
`-m` creates the home directory, `-u` sets the user ID and `-g` the primary group (the group ID, e.g. `-g 3000`, can also be used).'''

ANS[P+"4(c)"] = r'''```
nano filename
```
*(or `vi filename` / `vim filename`)*'''

# ---------- repeated papers ----------
for q in ["1(a)","1(b)","1(c)","2(a)","2(b)(i)","2(b)(ii)","3(a)","3(b)","3(c)",
          "4(a)(i)","4(a)(ii)","4(b)(i)","4(b)(ii)","4(c)(i)","4(c)(ii)","4(c)(iii)"]:
    ALIAS["ec3123-2025-11-19#"+q] = "ec3123-2024-05-13#"+q
_m = {"1(a)":"1(a)","1(b)":"1(b)","1(c)":"1(c)","1(d)":"1(d)","2(a)":"2(a)","2(b)":"2(b)",
      "2(c)":"2(b′)","2(d)":"2(c)","3(a)":"3(a)","3(b)":"3(b)","3(c)":"3(c)","3(d)":"3(d)","3(e)":"3(e)",
      "4(a)(i)":"4(a)(i)","4(a)(ii)":"4(a)(ii)","4(b)(i)":"4(b)(i)","4(b)(ii)":"4(b)(ii)","4(c)":"4(c)"}
for a,b in _m.items():
    ALIAS["ec3123-2026-02-12#"+a] = "ec3123-2025-06-02#"+b
