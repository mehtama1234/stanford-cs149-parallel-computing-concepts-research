# Shared 64-Byte Cache Lines Serialize Eight Lock-Free Threads

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/false-sharing-cache-coherence.json`
- **Lab Verification:** `labs/lab04_false_sharing_cache_coherence.py` (`passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** can eight threads with zero software locks and separate per-thread variables still wait in line behind each other on an eight-core chip?

## 1. Source-Pinned Problem Statement
Stanford CS149 (*Shared-memory multicore architecture & cache coherence*, in `raw-material/sources/stanford-cs149-home.html`) explains why multi-threaded programs with no locks and disjoint per-thread variables can still serialize on multicore CPUs.

## 2. Mechanism & Hardware Granularity
- **Fixed 64-byte ownership blocks:** Hardware cache coherence tracks read and write ownership per **64-byte cache line**, not per 4-byte or 8-byte variable.
- **False sharing collision:** When 8 threads each update their own `counts[tid]` slot inside an `int32 counts[8]` array ($32$ bytes total), all 8 counters land on the **same single 64-byte cache line**. Every write by core $i$ invalidates that line in all other cores' private L1 caches, forcing exclusive ownership to bounce back and forth across the chip interconnect.
- **Fix:** Accumulate counts in private thread-local variables and write back once at the end, or pad each slot to 64 bytes (`alignas(64)`) so the 8 counters occupy 8 distinct cache lines.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — eliminates cross-core cache-line invalidation traffic and write stalls.
- **Read-Only Reversal:** If threads only *read* shared values on the same 64-byte cache line without writing, every core keeps a valid shared copy and zero invalidation traffic occurs.
- **Scope Boundary:** Applies to write-heavy shared-memory programs on cache-coherent multicore CPUs; explicit on-chip scratchpad memory or message-passing clusters do not use implicit hardware cache-line coherence in the same way.
