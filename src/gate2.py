import json
import sys

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "reports/metrics.json"
    with open(path) as f:
        r = json.load(f)

    checks = {
        "mape<=8.0": r["mape"] <= 8.0,
        "slice_spread_pp<=3.0": r["slice_spread_pp"] <= 3.0,
    }
    for k, ok in checks.items():
        print(("PASS " if ok else "FAIL ") + k)
    sys.exit(0 if all(checks.values()) else 1)
