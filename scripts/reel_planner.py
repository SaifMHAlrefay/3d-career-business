#!/usr/bin/env python3
"""Plan a demo reel: rank shots by quality, put the best first and the second-best last, trim to a
target length (60-90 s), and draft breakdown captions.

    python reel_planner.py shots.json --target 75
    shots.json: [{"name": "Hypercar turntable", "seconds": 8, "quality": 5, "did": "model, lookdev, lighting", "used": "HDRI"}]
    python reel_planner.py --selftest
"""
import argparse
import json
import sys


def plan(shots, target=75, min_len=60, max_len=90, card=3):
    ranked = sorted(shots, key=lambda s: (-s["quality"], s["seconds"]))
    chosen, t = [], 2 * card
    for s in ranked:
        if t + s["seconds"] <= max(target, min_len) or not chosen:
            chosen.append(s); t += s["seconds"]
    if len(chosen) >= 2:
        best, second, rest = chosen[0], chosen[1], chosen[2:]
        order = [best] + rest + [second]
    else:
        order = chosen
    cut = [s["name"] for s in ranked if s not in chosen]
    warn = []
    if t < min_len:
        warn.append(f"only {t:.0f}s — fine if every shot is strong; never pad with weak work")
    if any(s["quality"] <= 2 for s in chosen):
        warn.append("a low-quality shot made it in — consider cutting it")
    return {"total_seconds": round(t, 1), "order": [s["name"] for s in order], "cut": cut, "warnings": warn,
            "breakdown": [f"{s['name']}: I did {s.get('did', '?')}" + (f"; used {s['used']}" if s.get("used") else "")
                          for s in order]}


def selftest():
    shots = [{"name": f"S{i}", "seconds": 10, "quality": q} for i, q in enumerate([5, 4, 3, 2, 5, 4, 3, 1, 4])]
    p = plan(shots, target=75)
    assert p["total_seconds"] <= 90 and p["order"][0] == "S0" and p["order"][-1] == "S4" and "S7" in p["cut"]
    print(f"selftest ok: {len(p['order'])} shots, {p['total_seconds']} s, best first, weakest cut")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("shots", nargs="?")
    ap.add_argument("--target", type=float, default=75)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not a.shots:
        return selftest()
    print(json.dumps(plan(json.load(open(a.shots)), a.target), indent=2))


if __name__ == "__main__":
    sys.exit(main())
