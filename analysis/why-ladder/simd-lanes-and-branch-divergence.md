# Why If-Else Branches Waste Parallel Lanes on Vector and GPU Hardware

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs149-simd-divergence`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/stanford-cs149-home.html`
- **SHA-256:** `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** SIMD/SIMT hardware shares one instruction decoder across 8–32 arithmetic lanes so one instruction drives all lanes in lockstep.
2. **Why it helps:** Amortizing instruction fetch and decode over 32 lanes packs far more math units per square millimeter of silicon than 32 independent CPU cores.
3. **Why that matters (`boundary_constraint` limit):** Whenever lanes inside one lockstep group take different if/else branches, the hardware must execute both paths sequentially while masking off idle lanes, slashing utilization.
4. **Simple picture:** A drill sergeant shouting one command to a row of 32 soldiers: if half need to march left and half need to march right, one half must stand frozen while the other half moves.
5. **Disproof test:** If you sort or group work items so all 32 lanes in a warp take the same branch, full 32x throughput returns immediately.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `row`, `order`, `split`, `idle`, `group`
- **Question & purpose:** Why can a simple if-else check inside a GPU loop cut your speed in half even though each item only runs one side?
- **Plain answer:** Fast chips save space by having one boss shout the exact same order to a whole row of workers at once. When a split sends half the row down one path and half down another, the boss must run both paths one after the other while half the row sits idle. Sorting similar items into the same group eliminates idle seats.
- **Answer-changing condition:** If every worker in the same row takes the exact same branch, zero seats sit idle and the check costs almost nothing.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A tour guide leading 32 visitors who must stop at both the gift shop and the cafe because half the group wants each one.
- **What the analogy does NOT preserve:** Tourists could split up and meet later, whereas lockstep GPU lanes physically share one instruction stream and cannot diverge independently inside a warp.
- **Unfamiliar transfer puzzle:** A ray tracer assigns adjacent pixels to one 32-lane GPU warp. Rays hitting a smooth wall run fast, while rays bouncing randomly off foliage run 4x slower. Why?
- **Same mechanism:** Incoherent bounce directions cause branch divergence across lanes in the same warp, serializing execution.

### Transfer Rubric

- **Strong:** Identifies warp branch divergence from incoherent ray paths and recommends sorting/compacting rays by material or direction before shading.
- **Partial:** Says foliage is harder to compute without connecting to lockstep SIMD lane masking.
- **Misconception:** Thinks each GPU thread has its own independent instruction fetch unit like a full CPU core.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **SIMD / SIMT warp** | A lockstep group of arithmetic lanes executing one shared instruction stream simultaneously. |
| **Branch divergence** | Throughput loss when lanes in the same warp take different control-flow paths and must be masked sequentially. |

### Evidence Boundaries

- **Boundaries:** Covers SIMD/SIMT execution from Stanford CS149; newer GPUs allow finer thread scheduling but still pay lane-utilization penalties on divergent branches.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/stanford-cs149-home.html: Modern multi-core processors, SIMD, and GPU architecture
