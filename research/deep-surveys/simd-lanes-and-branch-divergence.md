# Divergent Branches Cut Lockstep 32-Lane Utilization to 50% or Less

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/simd-lanes-and-branch-divergence.json`
- **Lab Verification:** `labs/lab02_simd_lanes_and_branch_divergence.py` (`passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** does a single `if/else` branch cut the useful work of a 32-lane GPU group in half even when all 32 lanes stay powered on?

## 1. Source-Pinned Problem Statement
Stanford CS149 (Lectures 2–3: *A Modern Multi-Core Processor Part I & II — Forms of parallelism: multi-core, SIMD, and multi-threading; ISPC programming, abstraction vs. implementation*) analyzes how vector units and GPU warps pack more math units onto a chip by sharing one instruction fetch-and-decode unit across $W$ lanes (such as $W = 8$ CPU vector lanes or $W = 32$ GPU warp lanes).

## 2. Mechanism & Utilization Penalty
- **Coherent execution:** When all $W$ lanes follow the same code path, one instruction stream drives all $W$ math units together ($100\%$ lane utilization in $1$ pass).
- **Divergent control flow:** When lanes in the same lockstep group take $k$ different paths (such as an `if/else` split with $k=2$, or a 4-way `switch` with $k=4$), the shared instruction unit must run each path one after another while hardware masks disable inactive lanes.
- **Utilization impact:** On a 32-lane warp, a 2-way `if/else` cuts average lane utilization to $50\%$ ($2$ passes), and a 4-way `switch` cuts utilization to $25\%$ ($4$ passes).

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `boundary_constraint` — sharing one instruction decoder across $W$ lanes trades independent per-lane branching for silicon area and energy savings.
- **Reversal Condition:** Grouping or sorting work items by branch outcome before running them restores coherent warps and full $100\%$ lane utilization.
- **Hardware Scope:** Newer GPU designs support independent thread scheduling inside a warp, but lockstep execution remains the fast path and divergent warps still lose throughput under lane masking.
