# Why If-Else Branches Waste Parallel Lanes on Vector and GPU Hardware — Clean Companion Writeup

> **Domain:** `stanford-cs149-parallel-computing-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can a simple if-else check inside a GPU loop cut your speed in half even though each item only runs one side?

Fast chips save space by having one boss shout the exact same order to a whole row of workers at once. When a split sends half the row down one path and half down another, the boss must run both paths one after the other while half the row sits idle. Sorting similar items into the same group eliminates idle seats. If every worker in the row takes the same path, zero seats sit idle.

## 2. 5-Rung Why-Ladder
1. **What changed:** SIMD and SIMT hardware shares one instruction decoder across 8 to 32 arithmetic lanes so one instruction drives all lanes in lockstep.
2. **Why it helps:** Amortizing instruction fetch and decode over 32 lanes packs far more math units per square millimeter of silicon than 32 independent CPU cores.
3. **Why that matters:** Whenever lanes inside one lockstep group take different if-else branches, the hardware must execute both paths sequentially while masking off idle lanes, slashing utilization.
4. **Simple picture:** A drill sergeant shouting one command to a row of 32 soldiers: if half need to march left and half need to march right, one half must stand frozen while the other half moves.
5. **What would disprove it:** If you sort or group work items so all 32 lanes in a warp take the same branch, full 32x throughput returns immediately.

## 3. Analogy & Where It Breaks
- **Familiar example:** A tour guide leading 32 visitors who must stop at both the gift shop and the cafe because half the group wants each one.
- **Where it breaks:** Tourists could split up and meet later, whereas lockstep GPU lanes physically share one instruction stream and cannot diverge independently inside a warp.

## 4. Active-Recall Transfer Check
- **Scenario:** A ray tracer assigns adjacent pixels to one 32-lane GPU warp, where rays hitting a smooth wall run fast while rays bouncing randomly off foliage run 4x slower.
- **Question:** *Why does foliage run 4x slower, and how can you reorganize the rays to recover full speed?*
- **Strong answer:** Identifies warp branch divergence from incoherent ray paths and recommends sorting or compacting rays by material or direction before shading.
- **Common misconception:** Thinks each GPU thread has its own independent instruction fetch unit like a full CPU core.
