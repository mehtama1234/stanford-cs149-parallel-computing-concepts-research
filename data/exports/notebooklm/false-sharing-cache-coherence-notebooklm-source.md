# stanford-cs149-parallel-computing-concepts-research — Why Two Threads Editing Different Variables Can Still Stall Each Other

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

---

# Why Two Threads Editing Different Variables Can Still Stall Each Other

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** page, slot, snatch, pad, wait

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can two threads updating completely separate array slots slow each other down as if they shared a lock?

Chips move memory in fixed 64-byte pages rather than single numbers. If two workers update different slots sitting side by side on the exact same page, the hardware must snatch ownership of that whole page back and forth on every write. Adding empty pad space or using private totals eliminates the wait. If both workers only read the shared page, every core keeps its own copy with zero snatching.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Padding per-thread counters to separate 64-byte cache lines or accumulating in local stack variables stops independent threads from writing into the same hardware cache line.
2. **Why it helps:** Cache coherence hardware tracks ownership at 64-byte line granularity, not per variable; placing two threads' counters on one line forces constant invalidation ping-pong across cores.
3. **Why that matters:** Even with zero software locks and completely separate variables, hardware cache-line ping-pong serializes multi-core writes across the interconnect.
4. **Simple picture:** Two editors correcting completely different sentences printed on the same physical page of a book—they still have to snatch the single page back and forth on every single word.
5. **What would disprove it:** Pad each thread's counter by 64 bytes so each sits on its own cache line, and multi-core throughput jumps immediately with zero logic changes.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Two cooks sharing one small cutting board for completely different vegetables and constantly bumping elbows.
- **Where the analogy breaks:** Cooks notice elbow bumps immediately, whereas false sharing produces zero software errors or lock contention alerts—only mysterious slowdowns.
- **Boundary / counterexample:** Applies to write-heavy shared-memory workloads on cache-coherent multicores; read-only shared cache lines cause zero invalidation ping-pong.
- **Transfer puzzle:** An 8-thread histogram writes into an int counts[8] array where thread i only increments counts[i], and running on 8 cores is slower than 1 core. *Why does 8-core execution slow down, and what one-line fix eliminates the stall?*
  - *Strong answer:* Diagnoses false sharing on a single 64-byte cache line and fixes it by accumulating in a thread-local variable or padding each slot to 64 bytes.
  - *Common misconception:* Thinks separate array indices are automatically conflict-free on multicore hardware.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **False sharing** (hardware snatching a shared 64-byte page back and forth because separate writable slots sit on it), **Cache coherence (MESI)** (hardware rule ensuring only one core holds exclusive write ownership of a 64-byte page at a time)
- **Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0…`)
- **What proof does not establish:** Covers shared-memory coherence on x86/ARM multicores from Stanford CS149.
