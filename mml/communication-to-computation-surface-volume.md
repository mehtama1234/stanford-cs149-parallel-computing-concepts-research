# Why Square Grid Partitions Cut Boundary Messages Compared to Thin Strips

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** edge, inside, square, strip, talk

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When splitting a giant grid simulation across 16 computers, why do 4-by-4 square tiles beat 16 skinny horizontal strips?

Each computer only needs to talk to its neighbors about cells touching the shared edge, while doing math on every cell inside. Skinny strips have huge edges and very little inside, so computers spend most of their time talking. Compact square blocks shrink the edge for the exact same inside work. If every cell must talk to every other cell across the whole grid, square shapes cannot cut the talk.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** 2D and 3D spatial simulations partition domains into compact squares or cubes instead of thin 1D slabs across processors.
2. **Why it helps:** Compute scales with a tile's interior volume while neighbor communication scales only with its perimeter surface, so compact squares minimize the communication-to-computation ratio.
3. **Why that matters:** As cluster size grows, thin 1D strips spend almost all time exchanging ghost-cell boundaries over the network instead of updating interior cells.
4. **Simple picture:** Fencing four square pastures uses far less shared fence wire per acre of grass than slicing the farm into four long skinny bowling-alley strips.
5. **What would disprove it:** If every cell depends on every other cell globally (all-to-all interaction with no spatial locality), compact squares do not reduce communication volume.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Four roommates dividing a square garden into four corner squares instead of four long skinny rows so they have fewer shared borders to fence.
- **Where the analogy breaks:** In real clusters, network latency also penalizes message count: 2D blocks talk to 4 neighbors instead of 2, so for very small grids latency can favor 1D strips.
- **Boundary / counterexample:** Assumes nearest-neighbor spatial locality and bandwidth-bound transfers; on tiny grids where message startup latency dominates, 2-neighbor 1D strips can be faster.
- **Transfer puzzle:** A 2D weather grid of 1024x1024 cells runs on 16 nodes, comparing 16 horizontal strips (64x1024) versus 4x4 squares (256x256). *How many border cells does each node exchange per step in each layout, and when could strips still win?*
  - *Strong answer:* Computes 2048 vs 1024 border cells per node (2x reduction) and notes that 1D strips only win if per-message latency dominates bandwidth.
  - *Common misconception:* Assumes any equal-area split requires the same amount of neighbor communication.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Surface-to-volume ratio** (the ratio of communicated edge cells to computed inside cells), **Ghost cells (halo exchange)** (neighboring edge values copied between nodes before each update step)
- **Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0…`)
- **What proof does not establish:** Covers nearest-neighbor stencil partitioning from Stanford CS149 Lecture 6; assumes bandwidth dominates over message-count latency.
