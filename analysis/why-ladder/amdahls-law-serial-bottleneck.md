# Why Even a Tiny 10% Serial Step Caps Speedup at 10x Forever

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs149-amdahls-law`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/stanford-cs149-home.html`
- **SHA-256:** `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Amdahl's law decomposes total runtime into its un-parallelizable serial fraction s and parallel fraction (1-s), bounding speedup by 1 / (s + (1-s)/P).
2. **Why it helps:** Computing the serial ceiling before buying more cores immediately shows whether engineering effort belongs on parallelizing a serial lock rather than adding hardware.
3. **Why that matters (`waiting_or_movement` limit):** No amount of extra processors can shrink the serial portion, so a 10% serial setup step caps maximum speedup at 10x even on a million cores.
4. **Simple picture:** Hiring a hundred chefs to chop vegetables in 10 seconds still leaves dinner taking 30 minutes if every meal must bake one at a time in one single oven.
5. **Disproof test:** If problem size grows along with core count (Gustafson's weak scaling) so the serial setup stays fixed while parallel work grows 100x, effective speedup scales past Amdahl's fixed-size cap.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `line`, `part`, `wait`, `worker`, `cap`
- **Question & purpose:** Why does throwing 1,000 workers at a task sometimes barely make it faster than using 10 workers?
- **Plain answer:** Almost every job has one stubborn part that only one worker can do at a time. Adding a thousand workers shrinks the shared part almost to zero, but everyone still stands in line during that single-file wait. If ten percent of the job is single-file, total speed hits a hard cap of ten times faster forever.
- **Answer-changing condition:** If you use extra workers to tackle a much bigger job while keeping the single-file setup tiny, total output can keep growing smoothly.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Opening fifty airport baggage drop desks while still funneling every single passenger through one metal detector.
- **What the analogy does NOT preserve:** In real software, adding more cores often adds extra coordination overhead that makes the serial portion actually grow slightly with worker count.
- **Unfamiliar transfer puzzle:** A data loader spends 20% of each training step parsing JSON on 1 CPU core and 80% running matrix math on 1 GPU. Upgrading to an 8-GPU node speeds up training by only 3.3x instead of 8x. Why?
- **Same mechanism:** The 20% single-threaded CPU parsing step caps maximum speedup at 5x even with infinite GPUs.

### Transfer Rubric

- **Strong:** Computes the Amdahl ceiling (1/(0.2 + 0.8/8) = 3.33x) and moves effort to parallelizing the CPU data loader rather than buying more GPUs.
- **Partial:** Identifies the CPU loader as slow without quantifying the serial speedup cap.
- **Misconception:** Assumes buying 8 GPUs always yields an 8x training speedup.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Amdahl's law** | The hard speedup ceiling 1/(s + (1-s)/P) imposed by a program's serial fraction s. |
| **Weak vs strong scaling** | Keeping total problem size fixed versus growing problem size proportionally with processor count. |

### Evidence Boundaries

- **Boundaries:** Covers fixed-workload strong scaling from Stanford CS149; superlinear cache effects can occasionally appear when data fits in combined L2/L3 caches.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/stanford-cs149-home.html: Why parallelism and performance bounds
