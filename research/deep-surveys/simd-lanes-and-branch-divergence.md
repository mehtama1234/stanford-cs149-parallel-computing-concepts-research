# Deep Survey: SIMD Lanes and Branch Divergence

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/simd-lanes-and-branch-divergence.json`

## 1. Source-Pinned Problem Statement
Stanford CS149 (Lectures 2–3: A Modern Multi-Core Processor Part I & II — Forms of parallelism: multi-core, SIMD, and multi-threading; ISPC programming, abstraction vs. implementation) analyzes how SIMD vector units and GPU SIMT warps achieve high arithmetic density by sharing one instruction fetch/decode unit across $W$ lanes (e.g., $W = 8$ AVX lanes or $W = 32$ GPU warp lanes).

## 2. Mechanism & Utilization Penalty
- **Coherent execution:** When all $W$ lanes follow the same control-flow path, one instruction stream drives all $W$ ALUs simultaneously ($100\%$ lane utilization, $1$ pass).
- **Divergent control flow:** When lanes in the same lockstep group take $k$ distinct branch targets (e.g., an `if/else` split with $k=2$, or a 4-way `switch` with $k=4$), the shared instruction stream must execute each active branch sequentially while hardware execution masks disable non-participating lanes.
- **Utilization impact:** A 2-way divergent `if/else` halves average utilization to $50\%$ ($2$ passes), and a $k$-way divergent branch reduces utilization toward $1/k$.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `boundary_constraint` — sharing one instruction decoder across $W$ lanes trades independent control flow for silicon area and energy efficiency.
- **Reversal Condition:** Grouping or sorting work items by branch outcome before execution restores coherent warps and full $100\%$ lane utilization.
- **Hardware Scope:** Newer GPU architectures support independent thread scheduling at sub-warp granularity, but lockstep execution remains the fast path and divergent warps still incur lane-masking throughput losses.
