# Square Grid Tiles Cut Boundary Data Traffic in Half Across 16 Nodes

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/communication-to-computation-surface-volume.json`
- **Lab Verification:** `labs/lab03_communication_to_computation_surface_volume.py` (`passed`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** does cutting a 2D data grid into square tiles cut network data movement in half compared to cutting it into long thin strips?

## 1. Source-Pinned Problem Statement
Stanford CS149 (Lecture 6: *Program Optimization 2 — Locality and Communication: message passing, async vs. blocking sends/receives, pipelining, increasing arithmetic intensity*) examines how the shape of a data split controls network communication in grid and neighbor-update programs.

## 2. Mechanism & Geometric Scaling
Consider a $1024 \times 1024$ 2D grid split evenly across $P = 16$ compute nodes, so each node owns $65{,}536$ interior cells:

- **1D strip split ($16$ strips of $64 \times 1024$):** Each interior strip shares $2$ long edges of length $1024$, sending $2 \times 1024 = 2{,}048$ border cells per step across $2$ neighbors.
- **2D square split ($4 \times 4$ grid of $256 \times 256$ tiles):** Each interior tile shares $4$ shorter edges of length $256$, sending $4 \times 256 = 1{,}024$ border cells per step across $4$ neighbors.
- **Surface-to-volume effect:** Useful math scales with tile area ($L^2$), while network traffic scales with tile perimeter ($4L$). Square tiles have the shortest perimeter for a fixed area, cutting border traffic in half ($1{,}024$ vs. $2{,}048$ cells) at $P = 16$ and scaling as $O(\sqrt{P})$ instead of $O(P)$.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — compact 2D and 3D blocks minimize boundary data movement over network links.
- **Latency Boundary:** Square 2D tiles send messages to $4$ neighbors instead of $2$ (or $6$ instead of $2$ in 3D). On very small grids where per-message startup delay outweighs data size, fewer larger messages from 1D strips can finish faster.
- **Locality Boundary:** This gain holds for nearest-neighbor grid updates; all-to-all global communication gets no boundary reduction from spatial blocking.
