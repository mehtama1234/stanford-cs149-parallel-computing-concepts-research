"""Zero-GPU lab: Hardware multithreading latency hiding and register-pressure occupancy cliff."""
from __future__ import annotations


def _alu_utilization(
    active_warps: int,
    dram_latency_cycles: int = 400,
    compute_cycles_between_loads: int = 20,
) -> float:
    # Each warp does `compute_cycles_between_loads` work then stalls `dram_latency_cycles`.
    # With `active_warps` resident, total useful work per round-trip window is bounded by 100%.
    cycle_period = compute_cycles_between_loads + dram_latency_cycles
    util = min(1.0, (active_warps * compute_cycles_between_loads) / cycle_period)
    return util


def simulate() -> dict:
    """Verify latency hiding via warp occupancy and sweep registers/thread to find occupancy cliff."""
    dram_latency = 400
    compute_burst = 20
    low_occ_util = _alu_utilization(active_warps=2, dram_latency_cycles=dram_latency, compute_cycles_between_loads=compute_burst)
    high_occ_util = _alu_utilization(active_warps=24, dram_latency_cycles=dram_latency, compute_cycles_between_loads=compute_burst)
    assert low_occ_util < 0.15
    assert high_occ_util == 1.0

    # Parameter sweep: SM has 65,536 registers total; 32 threads/warp -> regs_per_warp = 32 * regs_per_thread
    total_sm_regs = 65_536
    threads_per_warp = 32
    max_hw_warps = 32
    sweep = []
    cliff_regs_per_thread = None
    for regs_per_thread in [16, 32, 64, 96, 128, 256]:
        resident_warps = min(max_hw_warps, total_sm_regs // (threads_per_warp * regs_per_thread))
        util = _alu_utilization(resident_warps, dram_latency, compute_burst)
        if util < 0.90 and cliff_regs_per_thread is None:
            cliff_regs_per_thread = regs_per_thread
        sweep.append({
            "regs_per_thread": regs_per_thread,
            "resident_warps": resident_warps,
            "alu_utilization": round(util, 3),
        })

    assert cliff_regs_per_thread == 128
    return {
        "lab": "lab06_latency_hiding_hardware_multithreading",
        "topic": "latency-hiding-hardware-multithreading",
        "status": "passed",
        "metrics": {
            "low_occupancy_2_warps_util": round(low_occ_util, 3),
            "high_occupancy_24_warps_util": round(high_occ_util, 3),
            "occupancy_cliff_regs_per_thread": cliff_regs_per_thread,
            "sweep": sweep,
        },
        "verified_claim": (
            f"2 resident warps achieve only {low_occ_util:.1%} ALU utilization vs {high_occ_util:.0%} at 24 warps; "
            f"sweeping register pressure hits the occupancy cliff at {cliff_regs_per_thread} regs/thread."
        ),
    }


if __name__ == "__main__":
    print(simulate())
