# Parallel Speed Hits Six Measurable Hardware Ceilings Before Core Counts Do

- **Domain:** Stanford CS149: Parallel Computing
- **Primary Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`, `selected_sections_read`)
- **Grounded In:** `research/deep-surveys/*.md` & `labs/lab01`–`lab06` (`data/exports/lab-verification-results.json`)
- **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

**Why** does running a program on 64 or 1,000 processor cores often deliver only a small fraction of the promised speedup?

## Why Extra Cores Only Multiply Speed When Work Stays Unblocked
Adding more processor cores only multiplies speed when every core stays fed with independent, balanced, unblocked work. Across Stanford CS149's core mechanisms and deterministic simulation experiments, parallel speed is governed by two fundamental limits: **`waiting_or_movement`** (cores sitting idle behind serial code, memory fetches, cache-line bouncing, network borders, or uneven chunks) and **`boundary_constraint`** (shared instruction decoders forcing lockstep lanes to mask off diverging paths).

## 1. The Serial Ceiling: Amdahl's Law (`lab01`)
When a fixed job has a serial fraction $s$ that must run on one core, total runtime is $T(P) = s + (1 - s)/P$ and speedup never reaches $1/s$.
- **Verified numbers ($s = 0.10$):** $P = 8$ cores reach $4.7059\times$; $P = 64$ cores reach $8.7671\times$; $P = 1{,}000$ cores reach $9.9108\times$ below the $10.0\times$ cap.
- **Implication:** Jumping $15.6\times$ in core count from $64$ to $1{,}000$ buys only $13.0\%$ more speed. Speed only scales past $1/s$ when problem size grows alongside $P$ (weak scaling) or when working data suddenly fits in combined on-chip caches.

## 2. Lockstep Lanes and Branch Divergence (`lab02`)
Vector units and GPU warps share one instruction fetch-and-decode unit across $W$ lanes ($W = 32$ in a GPU warp) to pack more math units onto silicon.
- **Verified numbers:** Coherent execution achieves $100\%$ lane utilization in $1$ pass. A 2-way `if/else` split cuts utilization to $50\%$ ($2$ passes), and a 4-way `switch` split cuts utilization to $25\%$ ($4$ passes).
- **Implication:** Grouping or sorting work items by branch outcome restores coherent warps and full utilization.

## 3. Data Shape and Network Traffic (`lab03`)
On distributed grids, useful math scales with interior area ($L^2$) while network border traffic scales with perimeter ($4L$).
- **Verified numbers:** On a $1024 \times 1024$ grid across $16$ nodes ($65{,}536$ cells per node), 1D strips ($64 \times 1024$) exchange $2{,}048$ border cells per node per step, while 2D square tiles ($256 \times 256$) exchange $1{,}024$ border cells per node per step—a $2.0\times$ traffic cut.
- **Implication:** Compact 2D and 3D tiles scale boundary traffic as $O(\sqrt{P})$ instead of $O(P)$, except on tiny grids where per-message startup delay favors fewer messages to $2$ neighbors over $4$.

## 4. Cache-Line Collisions Without Locks (`lab04`)
Multicore cache coherence tracks ownership in fixed **64-byte cache lines**, not individual 4-byte integers.
- **Verified numbers:** Eight 4-byte per-thread counters ($32$ bytes total) sit on $1$ shared 64-byte cache line, causing every write to invalidate other cores' private L1 copies. Padding each counter to 64 bytes isolates them onto $8$ separate cache lines.
- **Implication:** Accumulating in thread-local variables or padding to 64 bytes removes coherence ping-pong on write-heavy workloads. Read-only shared lines stay in Shared state with zero invalidation traffic.

## 5. Uneven Tasks and Work Stealing (`lab05`)
Static equal-count splits wait for the slowest chunk, while a single shared queue serializes all cores behind one lock. Local double-ended queues let each worker pop recent tasks from the top without locks while idle workers steal older chunks from the bottom of a busy neighbor's queue.
- **Verified numbers:** On a skewed 8-core workload, work stealing cuts completion time from $96.0$ to $30.4$ time units ($3.16\times$ speedup). Sweeping task count from $N = 16$ ($25.1$ units) to $N = 4{,}096$ ($50.6$ units) shows scheduling overhead eventually outweighs load-balance gains when tasks become too tiny.

## 6. Hiding 400-Cycle Memory Waits (`lab06`)
A GPU streaming multiprocessor keeps dozens of warp contexts resident in a large on-chip register file and switches to a ready warp in one clock cycle whenever the active warp stalls on main memory.
- **Verified numbers:** Holding $2$ resident warps yields only $9.5\%$ math-unit utilization, while $24$ resident warps reach $100\%$. Raising register demand per thread hits a cliff at $128$ registers/thread: resident warps drop from $21$ (at $96$ registers, $100\%$ utilization) to $16$ ($76.2\%$ utilization), and down to $8$ warps ($38.1\%$ utilization) at $256$ registers/thread.

## Measured Hardware Thresholds Across All Six Mechanisms
| Mechanism | Lab | Key Verified Result | Fundamental Limit |
| :--- | :--- | :--- | :--- |
| Serial fraction | `lab01` | $P=64 \to 8.77\times$, $P=1000 \to 9.91\times$ ($s=0.10$) | `waiting_or_movement` |
| Branch divergence | `lab02` | $100\% \to 50\%$ (2-way) $\to 25\%$ (4-way) | `boundary_constraint` |
| Grid tile shape | `lab03` | $2{,}048 \to 1{,}024$ border cells/node ($2.0\times$ cut) | `waiting_or_movement` |
| False sharing | `lab04` | $8$ counters on $1$ line $\to$ $8$ padded lines | `waiting_or_movement` |
| Work stealing | `lab05` | $96.0 \to 30.4$ time ($3.16\times$); $N=4{,}096$ crossover | `waiting_or_movement` |
| Hardware multithreading | `lab06` | $2$ warps ($9.5\%$) vs $24$ warps ($100\%$); $128$-reg cliff | `waiting_or_movement` |
