# Deep Survey: Amdahl's Law and the Serial Bottleneck

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/amdahls-law-serial-bottleneck.json`

## 1. Source-Pinned Problem Statement
Stanford CS149 (Lecture 1: Why Parallelism? Why Efficiency? — Challenges of parallelizing code, motivations for parallel chips, processor basics) introduces Amdahl's Law as the foundational performance bound for fixed-workload parallelization.

## 2. Mechanism & Analytical Bound
For a fixed workload where fraction $s \in [0, 1]$ is strictly serial and fraction $(1 - s)$ is perfectly parallelizable across $P$ processors, normalized runtime is:
$$T(P) = s + \frac{1 - s}{P}$$
Therefore, maximum speedup is bounded by:
$$S(P) = \frac{1}{s + \frac{1 - s}{P}} < \frac{1}{s}$$
- **Concrete example ($s = 0.10$):** At $P = 8$, $S(8) = 4.71\times$; at $P = 64$, $S(64) = 8.77\times$; at $P = 1000$, $S(1000) = 9.91\times$. Jumping from 64 to 1,000 cores ($15.6\times$ more hardware) buys only $13\%$ more speed.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — processors sit idle waiting while the serial fraction executes on one core.
- **Reversal Condition (Weak Scaling):** If problem size grows proportionally with $P$ (Gustafson's Law) while serial setup stays constant, effective parallel fraction grows and total throughput scales past the fixed-size Amdahl cap.
- **Superlinear Cache Caveat:** Real programs can occasionally exceed $P\times$ speedup on small $P$ if the working set suddenly fits inside combined L2/L3 caches, or underperform Amdahl's bound when synchronization overhead grows with $P$.
