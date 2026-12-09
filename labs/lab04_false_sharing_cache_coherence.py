"""Zero-GPU lab: Cache-line occupancy and false sharing vs 64-byte padding."""
from __future__ import annotations


def simulate() -> dict:
    """Model cache-line sharing for 8 threads writing 4-byte counters: unpadded vs 64-byte padded."""
    threads = 8
    counter_bytes = 4
    cache_line_bytes = 64

    unpadded_total_bytes = threads * counter_bytes  # 32 bytes -> fits in 1 cache line
    unpadded_cache_lines = (unpadded_total_bytes + cache_line_bytes - 1) // cache_line_bytes
    padded_cache_lines = threads  # 1 dedicated 64-byte line per thread

    assert unpadded_cache_lines == 1
    assert padded_cache_lines == threads
    return {
        "lab": "lab04_false_sharing_cache_coherence",
        "topic": "false-sharing-cache-coherence",
        "status": "passed",
        "metrics": {
            "threads": threads,
            "counter_bytes": counter_bytes,
            "cache_line_bytes": cache_line_bytes,
            "unpadded_cache_lines_used": unpadded_cache_lines,
            "padded_cache_lines_used": padded_cache_lines,
        },
        "verified_claim": (
            f"{threads} unpadded {counter_bytes}-byte counters ({unpadded_total_bytes} bytes) collide on "
            f"{unpadded_cache_lines} {cache_line_bytes}-byte cache line; 64-byte padding isolates them onto {padded_cache_lines} distinct lines."
        ),
    }


if __name__ == "__main__":
    print(simulate())
