import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))

from estimate import estimate


def test_basic_estimation():
    r = estimate(dau=10000, actions_per_user=20, peak_factor=3,
                 record_kb=2, retention_days=365, read_ratio=0.9,
                 latency_ms=200, availability=99.9)
    assert r["daily_requests"] == 200000
    assert abs(r["avg_qps"] - 2.31) < 0.01
    assert abs(r["peak_qps"] - 6.94) < 0.01
    assert abs(r["peak_read_qps"] + r["peak_write_qps"] - r["peak_qps"]) < 0.02
    assert abs(r["downtime_min_per_month"] - 43.2) < 0.1
    assert r["in_flight_concurrency_at_peak"] > 0


def test_availability_nines():
    r = estimate(dau=1000, actions_per_user=10, availability=99.99)
    assert abs(r["downtime_hours_per_year"] - 0.88) < 0.01


def test_invalid_input():
    try:
        estimate(dau=0, actions_per_user=10)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_basic_estimation()
    test_availability_nines()
    test_invalid_input()
    print("ok")
