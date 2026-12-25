"""Check solutions and recompute objective values.

usage:  python check.py                 check every file in solutions/
        python check.py NAME [NAME...]  check the given instances
Only the Python standard library is needed.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_instance(path):
    lines = [x.split() for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    head = dict(zip(lines[1][::2], lines[1][1::2]))
    n, m = int(head["N"]), int(head["M"])
    goods = lines[3:3 + m]
    nodes = lines[4 + m:6 + m + n]
    travel = [[float(v) for v in x] for x in lines[7 + m + n:9 + m + 2 * n]]
    return dict(
        n=n, m=m, K=int(head["K"]), Q=float(head["Q"]), T=float(head["T"]),
        beta=[float(x[1]) for x in goods], volume=[float(x[3]) for x in goods],
        kind=[x[3] for x in nodes], service=[float(x[4]) for x in nodes],
        people=[float(x[5]) for x in nodes], supply=[[float(v) for v in x[6:6 + m]] for x in nodes],
        travel=travel)


def check(d, routes, amounts, eps=1e-6):
    """amounts[i][m]: quantity picked up (pickup node) or delivered (demand node), in the unit of the instance"""
    n, m, vol = d["n"], d["m"], d["volume"]
    assert len(routes) <= d["K"], "too many vehicles"
    seen = [i for r in routes for i in r]
    assert len(seen) == len(set(seen)) and all(1 <= i <= n for i in seen), "a node is visited twice"
    for r in routes:
        path = [0] + r + [n + 1]
        time = sum(d["travel"][a][b] for a, b in zip(path, path[1:])) + sum(d["service"][i] for i in r)
        assert time <= d["T"] + eps, "route too long"
        load = [0.0] * m
        for i in r:
            sign = 1 if d["kind"][i] == "P" else -1
            for c in range(m):
                assert amounts[i][c] >= 0
                if sign > 0:
                    assert amounts[i][c] <= d["supply"][i][c] + eps * d["Q"] / vol[c], "more than supplied"
                load[c] += sign * amounts[i][c]
                assert load[c] >= -eps * d["Q"] / vol[c], "delivered before being picked up"
            assert sum(load[c] * vol[c] for c in range(m)) <= d["Q"] * (1 + eps), "vehicle capacity"
        assert all(abs(load[c]) * vol[c] <= eps * d["Q"] for c in range(m)), "vehicle returns loaded"


def objective(d, amounts):
    """weighted quantity minus population-weighted differences, equation (2) of the paper"""
    demand = [i for i in range(1, d["n"] + 1) if d["kind"][i] == "D"]
    total = sum(d["people"][i] for i in demand)
    value = quantity = 0.0
    for c in range(d["m"]):
        order = sorted(((amounts[i][c], d["people"][i]) for i in demand), key=lambda t: t[0] / t[1])
        given = below = got = gap = 0.0
        for y, p in order:
            gap += y * below - p * got
            below += p
            got += y
        value += d["beta"][c] * (got - gap / total)
        quantity += d["beta"][c] * got
    return value, quantity


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem for p in (ROOT / "solutions").glob("*.json"))
    worst = 0.0
    for name in names:
        d = read_instance(ROOT / "instances" / (name + ".txt"))
        s = json.loads((ROOT / "solutions" / (name + ".json")).read_text(encoding="utf-8"))
        a = [[0.0] * d["m"] for _ in range(d["n"] + 2)]
        for i, v in s["amounts"].items():
            a[int(i)] = v
        check(d, s["routes"], a)
        z, _ = objective(d, a)
        worst = max(worst, abs(z / s["objective"] - 1))
        print(f"{name:32s} objective {z:14.4f}  feasible")
    print(f"{len(names)} solutions checked, largest relative difference from the reported value {worst:.1e}")
