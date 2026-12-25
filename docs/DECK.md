# Six Hardware Rules Decide Whether Extra Cores Actually Add Speed

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Grounded In:** `research/deep-surveys/*.md` & `data/exports/lab-verification-results.json` (`6/6 labs passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** do two programs running on the exact same parallel chip see wildly different speedups—from near-zero gain to full core scaling?

---

## Slide 1: The Core Problem
- Adding cores does not remove serial steps, memory waits, cache-line bouncing, network borders, or divergent branches.
- Across Stanford CS149, six deterministic labs verify the exact thresholds where parallel scaling breaks or recovers.

## Slide 2: A 10% Serial Step Caps 1,000 Cores (`lab01`)
- **Rule:** $S(P) = 1 / (s + (1 - s)/P) < 1/s$.
- **Verified numbers ($s = 0.10$):** $8$ cores $\to 4.71\times$; $64$ cores $\to 8.77\times$; $1{,}000$ cores $\to 9.91\times$ (cap $10.0\times$).
- **Takeaway:** $15.6\times$ more cores beyond $64$ adds only $13.0\%$ speed.
- **Limit:** `waiting_or_movement`.

## Slide 3: Divergent Branches Halve Lockstep Lane Work (`lab02`)
- **Rule:** All $32$ lanes in a GPU warp share one instruction fetch-and-decode unit.
- **Verified numbers:** Coherent path $\to 100\%$ utilization ($1$ pass); 2-way `if/else` $\to 50\%$ ($2$ passes); 4-way `switch` $\to 25\%$ ($4$ passes).
- **Takeaway:** Sort or group work by branch outcome before execution.
- **Limit:** `boundary_constraint`.

## Slide 4: Square Grid Tiles Halve Network Border Traffic (`lab03`)
- **Rule:** Compute grows with tile area ($L^2$), while border messages grow with perimeter ($4L$).
- **Verified numbers ($1024 \times 1024$ grid, $16$ nodes):** 1D strips send $2{,}048$ border cells/node; 2D squares send $1{,}024$ border cells/node ($2.0\times$ less traffic).
- **Takeaway:** Compact 2D/3D tiles cut traffic from $O(P)$ to $O(\sqrt{P})$ when bandwidth dominates startup delay.
- **Limit:** `waiting_or_movement`.

## Slide 5: 64-Byte Cache Lines Serialize Lock-Free Writes (`lab04`)
- **Rule:** Coherence tracks ownership per 64-byte cache line, not per 4-byte integer.
- **Verified numbers:** $8$ unpadded 4-byte counters ($32$ bytes) collide on $1$ cache line; 64-byte padding separates them onto $8$ lines.
- **Takeaway:** Keep write counters in thread-local variables or pad slots to 64 bytes.
- **Limit:** `waiting_or_movement`.

## Slide 6: Local Queues With Stealing Beat Static Splits by 3.16x (`lab05`)
- **Rule:** Workers pop local tasks from the top without locks; idle workers steal older chunks from a neighbor's bottom.
- **Verified numbers:** Skewed 8-core runtime drops from $96.0$ to $30.4$ units ($3.16\times$ speedup).
- **Boundary:** Too-fine splitting ($N = 4{,}096$ tiny tasks $\to 50.6$ units vs $25.1$ at $N = 16$) lets queue overhead dominate.
- **Limit:** `waiting_or_movement`.

## Slide 7: 24 Resident Warps Hide 400-Cycle Memory Waits (`lab06`)
- **Rule:** One-cycle hardware switching overlaps one warp's memory wait with another warp's ready math.
- **Verified numbers:** $2$ resident warps $\to 9.5\%$ utilization; $24$ warps $\to 100\%$ utilization.
- **Cliff:** At $128$ registers/thread, resident warps drop to $16$ ($76.2\%$ utilization) and at $256$ registers to $8$ ($38.1\%$).
- **Limit:** `waiting_or_movement`.

## Slide 8: Action Checklist
1. Shrink or overlap serial steps before buying more cores (`lab01`).
2. Group coherent branch paths across lockstep lanes (`lab02`).
3. Use compact 2D/3D tiles on bandwidth-bound grids (`lab03`).
4. Isolate per-thread writes onto separate 64-byte cache lines (`lab04`).
5. Use work stealing with coarse-enough tasks (`lab05`).
6. Cap per-thread registers so enough warps stay resident (`lab06`).
