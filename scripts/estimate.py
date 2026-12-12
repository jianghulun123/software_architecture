#!/usr/bin/env python3
"""Back-of-the-envelope capacity estimation for architecture design.

Pure standard library. Estimates average/peak QPS, read/write split,
storage growth, peak bandwidth, in-flight concurrency (Little's law),
and downtime budget for an availability target.

Example:
    python3 estimate.py --dau 10000 --actions-per-user 20 --peak-factor 3 \
        --record-kb 2 --retention-days 365 --read-ratio 0.9 \
        --latency-ms 200 --availability 99.9
"""

import argparse
import json


def estimate(dau, actions_per_user, peak_factor=3.0, record_kb=1.0,
             retention_days=365, read_ratio=0.9, latency_ms=200.0,
             availability=99.9):
    if dau <= 0 or actions_per_user <= 0:
        raise ValueError("dau and actions_per_user must be positive")
    if not 0.0 <= read_ratio <= 1.0:
        raise ValueError("read_ratio must be between 0 and 1")
    if not 0.0 < availability <= 100.0:
        raise ValueError("availability must be in (0, 100]")

    daily_requests = dau * actions_per_user
    avg_qps = daily_requests / 86400.0
    peak_qps = avg_qps * peak_factor
    peak_read_qps = peak_qps * read_ratio
    peak_write_qps = peak_qps * (1.0 - read_ratio)

    daily_data_gb = daily_requests * record_kb / 1_000_000.0
    storage_gb = daily_data_gb * retention_days
    peak_bandwidth_mbps = peak_qps * record_kb * 8.0 / 1000.0
    concurrency = peak_qps * latency_ms / 1000.0

    downtime_fraction = 1.0 - availability / 100.0
    downtime_min_per_month = downtime_fraction * 30 * 24 * 60
    downtime_hours_per_year = downtime_fraction * 365 * 24

    return {
        "daily_requests": round(daily_requests),
        "avg_qps": round(avg_qps, 2),
        "peak_qps": round(peak_qps, 2),
        "peak_read_qps": round(peak_read_qps, 2),
        "peak_write_qps": round(peak_write_qps, 2),
        "daily_data_gb": round(daily_data_gb, 3),
        "storage_gb_for_retention": round(storage_gb, 2),
        "peak_bandwidth_mbps": round(peak_bandwidth_mbps, 2),
        "in_flight_concurrency_at_peak": round(concurrency, 1),
        "downtime_min_per_month": round(downtime_min_per_month, 1),
        "downtime_hours_per_year": round(downtime_hours_per_year, 2),
        "assumptions": {
            "dau": dau,
            "actions_per_user_per_day": actions_per_user,
            "peak_factor": peak_factor,
            "record_kb": record_kb,
            "retention_days": retention_days,
            "read_ratio": read_ratio,
            "latency_ms": latency_ms,
            "availability_percent": availability,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dau", type=float, required=True)
    parser.add_argument("--actions-per-user", type=float, required=True)
    parser.add_argument("--peak-factor", type=float, default=3.0)
    parser.add_argument("--record-kb", type=float, default=1.0)
    parser.add_argument("--retention-days", type=float, default=365)
    parser.add_argument("--read-ratio", type=float, default=0.9)
    parser.add_argument("--latency-ms", type=float, default=200.0)
    parser.add_argument("--availability", type=float, default=99.9)
    args = parser.parse_args()

    result = estimate(
        dau=args.dau,
        actions_per_user=args.actions_per_user,
        peak_factor=args.peak_factor,
        record_kb=args.record_kb,
        retention_days=args.retention_days,
        read_ratio=args.read_ratio,
        latency_ms=args.latency_ms,
        availability=args.availability,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
