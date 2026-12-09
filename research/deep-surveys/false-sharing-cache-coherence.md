# Deep Survey: False Sharing and Cache Coherence

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/false-sharing-cache-coherence.json`

## 1. Source-Pinned Problem Statement
Stanford CS149 (Shared-memory multicore architecture & cache coherence topics in `raw-material/sources/stanford-cs149-home.html`) explains why multi-threaded programs with zero software locks and disjoint per-thread variables can still serialize on multicore CPUs.

## 2. Mechanism & Hardware Granularity
- **Cache-line ownership (MESI):** Hardware cache coherence protocols track read/write ownership at fixed **64-byte cache-line granularity**, not per 4-byte or 8-byte variable.
- **False sharing:** If 8 threads each update `counts[tid]` in an `int32 counts[8]` array (32 bytes total), all 8 elements reside on the *same* 64-byte cache line. Every write by core $i$ invalidates the line in all other cores' private L1 caches, forcing exclusive ownership ping-pong across the coherence interconnect.
- **Fix:** Accumulate in thread-local registers/stack variables and write once at the end, or pad each slot to 64 bytes (`alignas(64)`) so each thread owns a distinct cache line.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — eliminates cross-core cache-line invalidation traffic and stalls.
- **Read-Only Reversal:** If threads only *read* shared data on the same 64-byte cache line without writing, every core holds a valid Shared (`S`) copy and zero invalidation traffic occurs.
- **Scope Boundary:** Applies to write-heavy shared-memory workloads on cache-coherent multicores; GPU shared memory or distributed-memory message passing does not use implicit hardware cache-line coherence in the same way.
