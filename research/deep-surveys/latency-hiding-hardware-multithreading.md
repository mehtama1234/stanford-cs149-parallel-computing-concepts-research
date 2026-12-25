# Holding 24 Active Thread Groups Hides 400-Cycle Memory Waits

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/latency-hiding-hardware-multithreading.json`
- **Lab Verification:** `labs/lab06_latency_hiding_hardware_multithreading.py` (`passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** can a GPU keep its math units 100% busy when every main-memory read takes more than 400 clock cycles to return?

## 1. Source-Pinned Problem Statement
Stanford CS149 (*Forms of parallelism: multi-core, SIMD, and multi-threading*, *Finish up multi-threaded and latency vs. bandwidth*, and *GPU Architecture and CUDA Programming* in `raw-material/sources/stanford-cs149-home.html`) explains how throughput-oriented chips keep arithmetic units busy despite 400+ cycle main-memory fetch delays without spending chip area on huge CPU caches.

## 2. Mechanism & Occupancy Tradeoff
- **Single-context stall:** With only one thread context on a core, a 400-cycle main-memory read leaves the math units idle for hundreds of cycles waiting for data to arrive.
- **One-cycle hardware switching:** A GPU multiprocessor stores dozens of runnable warp contexts at once inside a large on-chip register file. When the active warp waits on memory, the hardware scheduler switches in one clock cycle to another ready warp. In verification runs, 2 resident warps achieve only $9.5\%$ math-unit utilization, whereas 24 resident warps reach $100\%$.
- **Register-pressure cliff:** Because the on-chip register file has fixed size, using more registers per thread reduces how many warps can stay resident. At $16$–$96$ registers per thread, $21$–$32$ warps fit and utilization stays $100\%$; at $128$ registers per thread, resident warps drop to $16$ and utilization falls to $76.2\%$ (and $38.1\%$ at $256$ registers).

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — hides unavoidable main-memory wait time by overlapping one warp's memory fetch with other warps' ready math steps.
- **Reversal Condition:** If per-thread register or shared-memory demand pushes resident warp count below the latency-hiding threshold, math-unit utilization drops sharply.
- **Scope Boundary:** Maximizes total work per second across many independent threads; a single thread still finishes slower than on a latency-focused CPU core.
