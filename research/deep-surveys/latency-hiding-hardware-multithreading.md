# Deep Survey: Latency Hiding via Hardware Multithreading

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/latency-hiding-hardware-multithreading.json`

## 1. Source-Pinned Problem Statement
Stanford CS149 (*Forms of parallelism: multi-core, SIMD, and multi-threading*, *Finish up multi-threaded and latency vs. bandwidth*, and *GPU Architecture and CUDA Programming* in `raw-material/sources/stanford-cs149-home.html`) explains how throughput-oriented processors keep ALUs busy despite 400+ cycle DRAM memory-fetch latencies without dedicating die area to giant out-of-order CPU caches.

## 2. Mechanism & Occupancy Tradeoff
- **Single-context stall:** With only one thread context per core, a 400-cycle DRAM fetch leaves arithmetic units idle for hundreds of cycles waiting on data movement.
- **Zero-cycle hardware multithreading:** A GPU streaming multiprocessor (SM) holds dozens of runnable warp contexts simultaneously in a large on-chip register file. When the active warp stalls on memory, the warp scheduler switches in one clock cycle to another ready warp.
- **Register-pressure occupancy limit:** Because the on-chip register file has fixed capacity, increasing registers per thread reduces the number of resident warps (occupancy). Below the Little's Law threshold needed to cover DRAM latency, ALUs sit idle waiting on memory.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — hides unavoidable DRAM fetch latency by overlapping one warp's memory wait with other warps' ready arithmetic.
- **Reversal Condition:** If per-thread register or shared-memory usage drops resident occupancy below the latency-hiding threshold, utilization collapses.
- **Scope Boundary:** Maximizes aggregate throughput across many independent threads; single-thread latency remains slower than a latency-optimized out-of-order CPU core.
