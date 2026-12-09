"""Zero-GPU lab: Dynamic work stealing vs static chunking and granularity crossover."""
from __future__ import annotations

from collections import deque


def _simulate_static(tasks: list[float], n_workers: int) -> float:
    chunk = len(tasks) // n_workers
    loads = [0.0] * n_workers
    for w in range(n_workers):
        start = w * chunk
        end = len(tasks) if w == n_workers - 1 else (w + 1) * chunk
        loads[w] = sum(tasks[start:end])
    return max(loads)


def _simulate_work_stealing(
    tasks: list[float], n_workers: int, local_pop_cost: float, steal_cost: float
) -> tuple[float, int]:
    deques = [deque() for _ in range(n_workers)]
    for idx, cost in enumerate(tasks):
        deques[idx % n_workers].append(cost)

    worker_finish = [0.0] * n_workers
    steals = 0
    while any(deques):
        # Advance the earliest-free worker
        w = min(range(n_workers), key=lambda i: worker_finish[i])
        if deques[w]:
            cost = deques[w].pop()  # LIFO local pop
            worker_finish[w] += cost + local_pop_cost
        else:
            # Steal from busiest neighbor's bottom (FIFO)
            victims = [i for i in range(n_workers) if deques[i]]
            if not victims:
                break
            v = max(victims, key=lambda i: len(deques[i]))
            cost = deques[v].popleft()
            worker_finish[w] += cost + steal_cost
            steals += 1
    return max(worker_finish), steals


def simulate() -> dict:
    """Compare static vs work-stealing on skewed tasks and sweep granularity to find overhead crossover."""
    n_workers = 8
    # Skewed workload: middle quarter is 12x heavier than borders
    base_tasks = [12.0 if 16 <= i < 32 else 1.0 for i in range(64)]
    static_time = _simulate_static(base_tasks, n_workers)
    steal_time, steals = _simulate_work_stealing(base_tasks, n_workers, local_pop_cost=0.05, steal_cost=0.2)
    speedup = static_time / steal_time
    assert speedup > 2.0

    # Parameter sweep: chop total work (200.0) into N tasks -> tiny tasks hit scheduling-overhead crossover
    total_work = 200.0
    local_pop_cost = 0.05
    steal_cost = 0.2
    static_ideal_even = total_work / n_workers  # baseline without scheduling overhead
    sweep = []
    crossover_n_tasks = None
    for n_tasks in [16, 64, 256, 1024, 4096]:
        task_cost = total_work / n_tasks
        tasks = [task_cost] * n_tasks
        ws_time, _ = _simulate_work_stealing(tasks, n_workers, local_pop_cost, steal_cost)
        overhead_exceeds = ws_time > static_ideal_even * 1.5
        if overhead_exceeds and crossover_n_tasks is None:
            crossover_n_tasks = n_tasks
        sweep.append({"n_tasks": n_tasks, "task_cost": round(task_cost, 4), "ws_time": round(ws_time, 2)})

    assert crossover_n_tasks == 4096
    return {
        "lab": "lab05_dynamic_work_stealing_load_balance",
        "topic": "dynamic-work-stealing-load-balance",
        "status": "passed",
        "metrics": {
            "static_skew_time": round(static_time, 2),
            "work_stealing_time": round(steal_time, 2),
            "skew_speedup_x": round(speedup, 2),
            "steals": steals,
            "overhead_crossover_n_tasks": crossover_n_tasks,
            "sweep": sweep,
        },
        "verified_claim": (
            f"Work stealing cuts skewed 8-core completion from {static_time:.1f} to {steal_time:.2f} "
            f"({speedup:.2f}x speedup); sweeping task count shows scheduling overhead dominates at N={crossover_n_tasks}."
        ),
    }


if __name__ == "__main__":
    print(simulate())
