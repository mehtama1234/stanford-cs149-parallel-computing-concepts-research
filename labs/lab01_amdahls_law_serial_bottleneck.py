"""Zero-GPU lab: Amdahl's Law fixed-workload speedup ceiling."""
from __future__ import annotations


def simulate() -> dict:
    """Verify Amdahl's Law speedup S(P) = 1 / (s + (1-s)/P) for s=0.10."""
    s = 0.10
    speedups = {p: round(1.0 / (s + (1.0 - s) / p), 4) for p in (1, 8, 64, 1000)}
    asymptotic_cap = 1.0 / s
    assert speedups[1000] < asymptotic_cap
    assert speedups[64] < speedups[1000]
    return {
        "lab": "lab01_amdahls_law_serial_bottleneck",
        "topic": "amdahls-law-serial-bottleneck",
        "status": "passed",
        "metrics": {
            "serial_fraction": s,
            "asymptotic_cap": asymptotic_cap,
            "speedup_p8": speedups[8],
            "speedup_p64": speedups[64],
            "speedup_p1000": speedups[1000],
        },
        "verified_claim": (
            f"At s={s:.2f}, jumping from 64 cores ({speedups[64]:.2f}x) to 1,000 cores "
            f"({speedups[1000]:.2f}x) gains only {(speedups[1000]/speedups[64]-1)*100:.1f}% speed below the {asymptotic_cap:.1f}x cap."
        ),
    }


if __name__ == "__main__":
    print(simulate())
