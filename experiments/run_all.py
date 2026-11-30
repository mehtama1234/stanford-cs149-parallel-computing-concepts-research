#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for Stanford CS149 Parallel Computing."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_amdahl_ceiling() -> dict:
    # Speedup S(P) = 1 / (s + (1-s)/P) for s=0.10 across P=1, 8, 64, 1000
    s = 0.10
    ps = [1, 8, 64, 1000]
    bars = []
    for p in ps:
        sp = 1.0 / (s + (1.0 - s) / p)
        bars.append({"label": f"{p} cores (10% serial)", "value": round(sp, 2), "display": f"{sp:.2f}x speedup", "highlight": p == 1000})
    return {
        "id": "amdahl_ceiling",
        "title": "Experiment 1: 10% Serial Fraction Caps 1,000 Cores at 9.91x Speedup",
        "limit": "waiting_or_movement",
        "finding": "With just 10% serial code, jumping from 64 cores (8.77x) to 1,000 cores (9.91x) buys only 13% more speed while spending 15.6x more hardware.",
        "chart_title": "Total Speedup vs Core Count at 10% Serial Fraction (ceiling = 10x)",
        "bars": bars,
    }


def exp_simd_divergence() -> dict:
    # 32-lane warp: 0% divergent (all take same path = 1 pass) vs 50/50 split (2 passes) vs 4-way switch (4 passes)
    return {
        "id": "simd_divergence",
        "title": "Experiment 2: Branch Divergence Multiplies Warp Execution Passes",
        "limit": "boundary_constraint",
        "finding": "When lanes in a 32-wide warp stay coherent, throughput is 100% (1 pass). A 2-way divergent branch halves utilization (50%), and a 4-way switch cuts it to 25%.",
        "chart_title": "Effective Warp Lane Utilization (%) Under Branch Divergence",
        "bars": [
            {"label": "Coherent warp (1 branch)", "value": 100, "display": "100% utilized", "highlight": True},
            {"label": "2-way divergent if/else", "value": 50, "display": "50% utilized", "highlight": False},
            {"label": "4-way divergent switch", "value": 25, "display": "25% utilized", "highlight": False},
        ],
    }


def exp_surface_to_volume() -> dict:
    # 1024x1024 grid across 16 nodes: 1D strips (64x1024) vs 2D squares (256x256)
    strip_halo = 2 * 1024
    square_halo = 4 * 256
    return {
        "id": "surface_to_volume",
        "title": "Experiment 3: 4x4 Square Tiles Halve Boundary Messages vs 16 Thin Strips",
        "limit": "waiting_or_movement",
        "finding": f"On a 1024x1024 grid across 16 nodes, 2D square tiles exchange {square_halo} halo cells per node vs {strip_halo} for 1D strips ({strip_halo//square_halo}x less network traffic).",
        "chart_title": "Boundary Halo Cells Exchanged per Node per Step (lower is better)",
        "bars": [
            {"label": "16 thin strips (64 x 1024)", "value": strip_halo, "display": f"{strip_halo} halo cells", "highlight": False},
            {"label": "4x4 squares (256 x 256)", "value": square_halo, "display": f"{square_halo} halo cells (2x less)", "highlight": True},
        ],
    }


def main() -> int:
    results = {"experiments": [exp_amdahl_ceiling(), exp_simd_divergence(), exp_surface_to_volume()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} Stanford CS149 lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
