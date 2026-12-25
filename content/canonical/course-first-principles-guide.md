---
course: stanford-cs149-parallel-computing-concepts-research
fundamental_limit: waiting_or_movement
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Parallel Computing From First Principles

> Adding more processor cores only speeds up a program when work divides evenly without serial bottlenecks, shared locks, or fighting over cache lines.

## Serial Fractions, Load Imbalance, and Cache Fights Cap Parallel Speedup
<!-- section:core -->
*Running on sixty-four cores barely beats eight cores if 10% of the job must stay single-file, one worker gets stuck with extra work, or cores keep overwriting the same memory line.*

**The Question:** Why does rewriting a program for sixty-four processor cores often deliver only a five-times speedup instead of sixty-four times?

Splitting work across many cores looks simple on paper, yet three physical walls appear immediately. First, any single-file serial section sets a hard ceiling on total speedup no matter how many cores you add. Second, if one worker gets a heavier piece of work, sixty-three cores finish early and sit idle waiting for the slowest worker. Third, when multiple cores read and write nearby memory addresses, hardware coherence traffic bounces data back and forth across the chip, turning parallel math into slow memory waiting.

## Five Whys: From Disappointing Multi-Core Speedups Down to Parallel Hardware Limits
<!-- section:whys -->
*Five steps from adding more cores down to serial ceilings and cache coherence.*

1. **Why can a program with 10% single-file code never run more than ten times faster even on a thousand cores?**
   Even if the parallel 90% finished instantaneously, the single-file 10% still takes its full original time.
2. **Why do parallel workers often sit half-idle even when the code has almost no single-file section?**
   Static work splits assign uneven chunks whenever some items take longer than others, leaving fast cores waiting for the slowest worker.
3. **Why does sharing one global lock or counter across sixty-four cores wreck performance?**
   Every core lines up single-file waiting to update the exact same memory address, turning parallel hardware back into a serial queue.
4. **Why do two cores writing two completely different variables sometimes still slow each other down?**
   If both variables sit inside the exact same cache line, the chip hardware must ping-pong that memory block back and forth between cores on every write.
5. **What hard limit sits at the bottom?**
   Synchronization, serial dependencies, and physical cache-coherence traffic bound parallel scaling: true speed comes from independent local data, balanced dynamic work queues, and minimal sharing.

## Where Parallel Computing Works — and Where It Stops
<!-- section:boundary -->
*The exact boundary between clean parallel scaling and inherent serial dependencies.*

- **What Works Today:** Wide vector lanes for uniform data, dynamic work-stealing queues, lock-free local accumulators, and cache-line-aligned data layouts.
- **Physical Reality:** Summing a million numbers by letting each core sum its own local slice and combining sixty-four totals once at the end avoids a million lock collisions.
- **Where This Rule Stops:** Problems where every single step depends strictly on the previous step's result cannot be sped up by adding more cores without changing the underlying algorithm.
- **What Would Prove This Wrong:** If a program spending 20% of its time in an unavoidable serial section ran ten times faster on twenty cores, serial speedup ceilings would fail.

*Draft under human review.*
