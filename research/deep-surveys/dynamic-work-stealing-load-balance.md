# Deep Survey: Dynamic Work Stealing and Load Balance

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/dynamic-work-stealing-load-balance.json`

## 1. Source-Pinned Problem Statement
Stanford CS149 (*Achieving good work distribution while minimizing overhead, scheduling Cilk programs with work stealing*, in `raw-material/sources/stanford-cs149-home.html`) addresses irregular parallel workloads where task costs vary unpredictably across spatial regions or recursive subtrees.

## 2. Mechanism & Granularity Tradeoff
- **Static partitioning:** Dividing work into $P$ equal-count chunks finishes only as fast as the slowest, heaviest chunk, leaving early-finishing cores idle.
- **Centralized dynamic queue:** Eliminates load imbalance but serializes every task pop on a single shared lock, creating severe contention as core count $P$ grows.
- **Work-stealing deques:** Each worker maintains a local double-ended queue (deque). Workers push and pop locally from the top (LIFO) for cache locality with zero lock contention, and idle workers steal from the bottom (FIFO) of a busy neighbor's deque to grab coarse subtrees.
- **Granularity crossover:** If tasks are decomposed too finely, per-task deque push/pop and steal overhead exceeds the useful compute inside each task.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — eliminates both idle tail-wait from static skew and central-lock waiting from global queues.
- **Reversal Condition:** When task duration drops below scheduling and stealing overhead, finer decomposition slows total completion below static or coarser chunking.
- **Scope Boundary:** Covers shared-memory task scheduling (e.g., Cilk-style fork-join); distributed work stealing across network nodes faces much higher steal-latency penalties.
