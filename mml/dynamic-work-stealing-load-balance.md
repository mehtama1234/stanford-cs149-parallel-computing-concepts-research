# Why Dynamic Task Queues Beat Static Chunks When Work Is Uneven

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** pile, uneven, steal, idle, tiny

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How do you divide unpredictable chores among eight workers so nobody finishes early and sits idle while one worker is buried?

Splitting uneven chores into eight fixed piles leaves fast workers sitting idle while one unlucky pile drags on. Giving everyone one shared central pile makes workers fight over the same doorway. Instead, give each worker a local pile and let an idle worker steal from the back of a busy neighbor's pile.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Work-stealing schedulers let each worker pop fine-grained tasks from its own local deque and steal chunks from busy neighbors' deques only when its own queue runs empty.
2. **Why it helps:** Workers stay balanced when task costs are unpredictable without hammering a single central lock on every task.
3. **Why that matters:** Static equal partitioning finishes only as fast as the slowest unlucky core, while a single global work queue creates severe lock contention.
4. **Simple picture:** Cashiers each serving their own line, and the moment one cashier finishes early, they pull the person from the back of the longest neighboring line.
5. **What would disprove it:** If tasks are broken too tiny (microsecond granularity), queue push/pop and stealing overhead exceeds the actual work inside each task.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Moving boxes out of a house where each person grabs from their own room and helps carry boxes from the heaviest room once theirs is empty.
- **Where the analogy breaks:** Work-stealing deques pop from the local top (LIFO) for cache locality and steal from the neighbor's bottom (FIFO) to grab larger coarse subtrees and avoid contention.
- **Boundary / counterexample:** When task granularity drops below scheduling and steal overhead, finer decomposition slows total runtime below coarser chunking.
- **Transfer puzzle:** Rendering a fractal image splits the screen into 8 horizontal strips for 8 CPU cores, but the middle strip takes 10x longer than the empty borders. How should the scheduler partition the image? *Why do many medium tiles with work stealing beat both 8 static strips and per-pixel tasks?*
  - *Strong answer:* Replaces 8 static strips with many medium-sized tiles managed by per-core work-stealing queues, balancing load without central-queue contention or tiny-tile overhead.
  - *Common misconception:* Thinks static equal-area division always gives equal work per core.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Work-stealing scheduler** (decentralized load balancer where idle cores steal coarse tasks from the opposite end of busy cores' local deques), **Granularity tradeoff** (choosing task size small enough to balance uneven load yet large enough to amortize scheduling cost)
- **Source:** `raw-material/sources/stanford-cs149-home.html` (SHA-256: `d23b6d1b7b573cc0…`)
- **What proof does not establish:** Covers shared-memory task scheduling from Stanford CS149; distributed cross-node stealing pays much higher network latency.
