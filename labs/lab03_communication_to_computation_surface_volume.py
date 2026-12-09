"""Zero-GPU lab: Surface-to-volume halo traffic for 1D strips vs 2D square tiles."""
from __future__ import annotations


def simulate() -> dict:
    """Compare halo cells exchanged per node on a 1024x1024 grid across 16 nodes."""
    n = 1024
    nodes = 16
    strip_halo = 2 * n  # 16 strips of 64x1024 -> 2 edges of length 1024
    square_side = n // 4  # 4x4 grid -> 256x256
    square_halo = 4 * square_side  # 4 edges of length 256
    reduction = strip_halo / square_halo
    assert square_halo < strip_halo
    return {
        "lab": "lab03_communication_to_computation_surface_volume",
        "topic": "communication-to-computation-surface-volume",
        "status": "passed",
        "metrics": {
            "grid_dim": n,
            "nodes": nodes,
            "strip_halo_cells_per_node": strip_halo,
            "square_halo_cells_per_node": square_halo,
            "halo_reduction_factor": reduction,
        },
        "verified_claim": (
            f"On a {n}x{n} grid across {nodes} nodes, 2D square tiles exchange {square_halo} halo cells/node "
            f"vs {strip_halo} for 1D strips ({reduction:.0f}x less boundary traffic)."
        ),
    }


if __name__ == "__main__":
    print(simulate())
