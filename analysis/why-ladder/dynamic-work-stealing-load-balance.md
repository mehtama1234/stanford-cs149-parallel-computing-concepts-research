# Why Dynamic Task Queues Beat Static Chunks When Work Is Uneven

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs149-work-stealing`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/stanford-cs149-home.html`
- **SHA-256:** `d23b6d1b7b573cc0b2e9b69797c9d8ef7d22ebfe1363f75e3f939b17423c202c`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Work-stealing schedulers let each worker pop fine-grained tasks from its own local deque and steal chunks from busy neighbors' deques only when its own queue runs empty.
2. **Why it helps:** Workers stay balanced when task costs are unpredictable without hammering a single central lock on every task.
3. **Why that matters (`waiting_or_movement` limit):** Static equal partitioning finishes only as fast as the slowest unlucky core, while a single global work queue creates severe lock contention.
4. **Simple picture:** Cashiers each serving their own line, and the moment one cashier finishes early, they pull the person from the back of the longest neighboring line.
5. **Disproof test:** If tasks are broken too tiny (microsecond granularity), queue push/pop and stealing overhead exceeds the actual work inside each task.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `pile`, `uneven`, `steal`, `idle`, `tiny`
- **Question & purpose:** How do you divide unpredictable chores among eight workers so nobody finishes early and sits idle while one worker is buried?
- **Plain answer:** Splitting uneven chores into eight fixed piles leaves fast workers sitting idle while one unlucky pile drags on. Giving everyone one shared central pile makes workers fight over the same doorway. Instead, give each worker a local pile and let an idle worker steal from the back of a busy neighbor's pile.
- **Answer-changing condition:** If you chop chores into tiny pieces that take less time than grabbing them off a pile, scheduling overhead eats all the gain.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Moving boxes out of a house where each person grabs from their own room and helps carry boxes from the heaviest room once theirs is empty.
- **What the analogy does NOT preserve:** Work-stealing deques pop from the local top (LIFO) for cache locality and steal from the neighbor's bottom (FIFO) to grab larger coarse subtrees and avoid contention.
- **Unfamiliar transfer puzzle:** Rendering a fractal image splits the screen into 8 horizontal strips for 8 CPU cores, but the middle strip takes 10x longer than the empty borders. How should the scheduler partition the image?
- **Same mechanism:** Decomposing into many medium-sized tiles scheduled via work stealing balances uneven compute density while keeping cache locality.

### Transfer Rubric

- **Strong:** Replaces 8 static strips with many medium-sized tiles managed by per-core work-stealing queues, balancing load without central-queue contention or tiny-tile overhead.
- **Partial:** Suggests a dynamic queue of tiles without addressing central-lock contention or tile granularity.
- **Misconception:** Thinks static equal-area division always gives equal work per core.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Work-stealing scheduler** | Decentralized load balancer where idle cores steal coarse tasks from the opposite end of busy cores' local deques. |
| **Granularity tradeoff** | Choosing task size small enough to balance uneven load yet large enough to amortize scheduling cost. |

### Evidence Boundaries

- **Boundaries:** Covers shared-memory task scheduling from Stanford CS149.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/stanford-cs149-home.html: Work distribution, scheduling, and load balancing
