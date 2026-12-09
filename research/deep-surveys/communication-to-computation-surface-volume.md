# Deep Survey: Communication-to-Computation Surface-to-Volume Ratio

- **Domain:** `stanford-cs149-parallel-computing-concepts-research`
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Supporting Prior Pass:** `analysis/why-ladder/communication-to-computation-surface-volume.json`

## 1. Source-Pinned Problem Statement
Stanford CS149 (Lecture 6: Program Optimization 2 — Locality and Communication: message passing, async vs. blocking sends/receives, pipelining, increasing arithmetic intensity) examines how domain decomposition shape governs communication overhead in distributed grid and stencil computations.

## 2. Mechanism & Geometric Scaling
Consider a $1024 \times 1024$ 2D grid partitioned across $P = 16$ nodes, where each node owns $65{,}536$ interior cells:
- **1D strip decomposition ($16$ strips of $64 \times 1024$):** Each interior strip exchanges $2$ horizontal borders of length $1024$, totaling $2 \times 1024 = 2048$ halo cells per node per step (talking to $2$ neighbors).
- **2D square decomposition ($4 \times 4$ grid of $256 \times 256$ tiles):** Each interior tile exchanges $4$ edges of length $256$, totaling $4 \times 256 = 1024$ halo cells per node per step (talking to $4$ neighbors).
- **Surface-to-volume effect:** Interior compute scales with tile area ($L^2$), while halo bandwidth scales with perimeter ($4L$). Square tiles minimize perimeter for fixed area, halving halo traffic ($1024$ vs. $2048$ cells) at $P=16$ and scaling as $O(\sqrt{P})$ rather than $O(P)$.

## 3. Fundamental Limit & Evidence Boundaries
- **Fundamental Limit:** `waiting_or_movement` — compact 2D/3D partitions minimize boundary data movement across network links.
- **Latency Boundary:** 2D blocks communicate with $4$ neighbors instead of $2$ (or $6$ vs. $2$ in 3D). On very small grids where per-message latency dominates bandwidth, fewer larger messages (1D strips) can beat 2D tiles.
- **Locality Boundary:** Assumes nearest-neighbor stencil communication; all-to-all global interactions gain no surface-to-volume reduction from spatial blocking.
