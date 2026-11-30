# Why Two Threads Editing Different Variables Can Still Stall Each Other

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs149-false-sharing`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/stanford-cs149-home.html`
- **SHA-256:** `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Padding per-thread counters to separate 64-byte cache lines (or accumulating in local stack variables) stops independent threads from writing into the same hardware cache line.
2. **Why it helps:** Cache coherence hardware tracks ownership at 64-byte line granularity, not per variable; placing two threads' counters on one line forces constant invalidation ping-pong across cores.
3. **Why that matters (`waiting_or_movement` limit):** Even with zero software locks and completely separate variables, hardware cache-line ping-pong serializes multi-core writes across the interconnect.
4. **Simple picture:** Two editors correcting completely different sentences printed on the same physical page of a book—they still have to snatch the single page back and forth on every single word.
5. **Disproof test:** Pad each thread's counter by 64 bytes so each sits on its own cache line, and multi-core throughput jumps immediately with zero logic changes.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `page`, `slot`, `snatch`, `pad`, `wait`
- **Question & purpose:** How can two threads updating completely separate array slots slow each other down as if they shared a lock?
- **Plain answer:** Chips move memory in fixed 64-byte pages rather than single numbers. If two workers update different slots sitting side by side on the exact same page, the hardware must snatch ownership of that whole page back and forth on every write. Adding empty pad space or using private totals eliminates the wait.
- **Answer-changing condition:** If both workers only read the shared page and never write to it, every core keeps its own copy with zero snatching.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Two cooks sharing one small cutting board for completely different vegetables and constantly bumping elbows.
- **What the analogy does NOT preserve:** Cooks notice elbow bumps immediately, whereas false sharing produces zero software errors or lock contention alerts—only mysterious slowdowns.
- **Unfamiliar transfer puzzle:** An 8-thread histogram writes into an `int counts[8]` array where thread `i` only increments `counts[i]`. Running on 8 cores is slower than 1 core. Why, and what 1-line fix solves it?
- **Same mechanism:** All 8 integers (32 bytes) sit inside one single 64-byte cache line, triggering continuous coherence invalidation ping-pong.

### Transfer Rubric

- **Strong:** Diagnoses false sharing on a single 64-byte cache line and fixes it by accumulating in a thread-local variable (or padding each slot to 64 bytes).
- **Partial:** Suggests using local variables without explaining 64-byte cache-line coherence ownership.
- **Misconception:** Thinks separate array indices are automatically conflict-free on multicore hardware.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **False sharing** | Cache-coherence ping-pong caused by multiple cores writing to distinct variables that happen to occupy the same 64-byte cache line. |
| **Cache coherence (MESI)** | Hardware protocol guaranteeing only one core holds exclusive write ownership of a cache line at a time. |

### Evidence Boundaries

- **Boundaries:** Covers shared-memory coherence on x86/ARM multicores from Stanford CS149.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/stanford-cs149-home.html: Snooping cache coherence and false sharing
