# Local Work Queues With Neighbor Stealing Beat Static Splits by 3.16x

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/dynamic-work-stealing-load-balance.json`
- **Lab Verification:** `labs/lab05_dynamic_work_stealing_load_balance.py` (`passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** do uneven task sizes stall a fast multi-core chip when every core receives the exact same count of tasks at the start?

## 1. Source-Pinned Problem Statement
Stanford CS149 (*Achieving good work distribution while minimizing overhead, scheduling Cilk programs with work stealing*, in `raw-material/sources/stanford-cs149-home.html`) addresses irregular parallel workloads where task costs vary unpredictably across space or recursive trees.

## 2. Mechanism & Granularity Tradeoff
- **Static equal-count split:** Dividing work into $P$ equal-count chunks finishes only when the single heaviest chunk finishes, leaving early-finishing cores idle ($96.0$ time units on a skewed 8-core run).
- **Single shared queue:** Fixes uneven loads but forces every core to wait behind one shared lock on every task pickup, creating severe waiting as core count $P$ grows.
- **Per-worker queues with stealing:** Each worker keeps its own double-ended queue. It pushes and pops recent local tasks at the top without locks, preserving cache warmth, while idle workers steal older, larger chunks from the bottom of a busy neighbor's queue. In verification runs, this cuts skewed 8-core completion from $96.0$ to $30.4$ time units ($3.16\times$ speedup).
- **Granularity crossover:** Splitting work into tiny tasks increases queue and steal overhead. Sweeping task count from $N = 16$ ($25.1$ units) up to $N = 4{,}096$ ($50.6$ units) shows scheduling overhead eventually outweighs load-balance gains.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — removes both idle tail-wait from uneven static chunks and lock waiting on a single global queue.
- **Reversal Condition:** When individual task cost falls below queue push/pop and steal cost (such as $N = 4{,}096$ tiny tasks), finer splitting runs slower than coarser chunks.
- **Scope Boundary:** Covers shared-memory task scheduling on one machine; stealing across separate network machines faces much higher message-delay penalties.
