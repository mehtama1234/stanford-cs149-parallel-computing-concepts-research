# A 10% Serial Step Caps 1,000 Cores Below 10x Speedup

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/amdahls-law-serial-bottleneck.json`
- **Lab Verification:** `labs/lab01_amdahls_law_serial_bottleneck.py` (`passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** does jumping from 64 processor cores to 1,000 cores buy only 13% more speed when 90% of a program runs in parallel?

## 1. Source-Pinned Problem Statement
Stanford CS149 (Lecture 1: *Why Parallelism? Why Efficiency? — Challenges of parallelizing code, motivations for parallel chips, processor basics*) introduces Amdahl's Law as the core speed limit when splitting a fixed amount of work across more processors.

## 2. Mechanism & Analytical Bound
Suppose a fixed job has a fraction $s \in [0, 1]$ that must run one step at a time on a single core, while the remaining fraction $(1 - s)$ splits cleanly across $P$ cores. Normalized runtime is:

$$T(P) = s + \frac{1 - s}{P}$$

Maximum speedup is therefore capped by:

$$S(P) = \frac{1}{s + \frac{1 - s}{P}} < \frac{1}{s}$$

- **Concrete numbers ($s = 0.10$):** At $P = 8$ cores, speedup is $4.71\times$. At $P = 64$ cores, speedup is $8.77\times$. At $P = 1{,}000$ cores, speedup is $9.91\times$.
- **Diminishing hardware return:** Multiplying hardware by $15.6\times$ (from $64$ to $1{,}000$ cores) adds only $13.0\%$ more speed, because the $10\%$ single-core step never shrinks below $0.10$ of the original runtime.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — every extra core sits idle waiting while the single-core portion finishes.
- **Reversal Condition (Weak Scaling):** If the problem size grows in step with $P$ (Gustafson's Law) while the single-core setup stays constant, the parallel share grows and total work per second scales past the fixed-size cap.
- **Superlinear Cache Caveat:** Real programs can briefly beat $P\times$ speedup on small core counts if the working data suddenly fits inside combined on-chip caches, or fall short of the bound when coordination overhead grows with $P$.
