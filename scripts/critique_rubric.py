#!/usr/bin/env python3
"""Weighted critique rubric for 3D work. Scores 1-5 per criterion; weights by discipline;
returns overall score and the three biggest levers (lowest score x highest weight).

    python critique_rubric.py --discipline archviz --scores silhouette=4 lighting=2 materials=3 ...
    python critique_rubric.py --selftest
"""
import argparse
import json
import sys

CRITERIA = ["silhouette", "proportion", "topology", "materials", "lighting", "animation", "technical", "story"]
WEIGHTS = {
    "general":   dict.fromkeys(CRITERIA, 1.0),
    "game-asset": {"silhouette": 1.2, "proportion": 1.0, "topology": 1.5, "materials": 1.3, "lighting": 0.6,
                   "animation": 0.3, "technical": 1.5, "story": 0.6},
    "character": {"silhouette": 1.5, "proportion": 1.5, "topology": 1.3, "materials": 1.0, "lighting": 0.7,
                  "animation": 1.0, "technical": 1.0, "story": 1.2},
    "archviz":   {"silhouette": 0.5, "proportion": 1.2, "topology": 0.4, "materials": 1.5, "lighting": 1.8,
                  "animation": 0.6, "technical": 0.8, "story": 1.2},
    "motion":    {"silhouette": 1.0, "proportion": 0.6, "topology": 0.3, "materials": 1.0, "lighting": 1.2,
                  "animation": 1.8, "technical": 0.6, "story": 1.5},
}


def score(scores, discipline="general"):
    w = WEIGHTS[discipline]
    used = {k: v for k, v in scores.items() if k in w}
    if not used:
        raise ValueError("no known criteria scored")
    for v in used.values():
        if not 1 <= v <= 5:
            raise ValueError("scores are 1-5")
    tot = sum(used[k] * w[k] for k in used) / sum(w[k] for k in used)
    levers = sorted(used, key=lambda k: ((5 - used[k]) * w[k]), reverse=True)
    levers = [k for k in levers if used[k] < 5][:3]
    band = "portfolio-ready" if tot >= 4.3 else "strong, needs polish" if tot >= 3.5 else \
        "developing" if tot >= 2.5 else "early — focus on fundamentals"
    return {"discipline": discipline, "overall_out_of_5": round(tot, 2), "band": band, "top_levers": levers}


def selftest():
    r = score({"lighting": 2, "materials": 4, "proportion": 4, "story": 4}, "archviz")
    assert r["top_levers"][0] == "lighting" and 3 < r["overall_out_of_5"] < 4
    assert score(dict.fromkeys(CRITERIA, 5))["band"] == "portfolio-ready"
    print("selftest ok: archviz with weak lighting -> lighting is the top lever")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--discipline", choices=list(WEIGHTS), default="general")
    ap.add_argument("--scores", nargs="*", default=[])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not a.scores:
        return selftest()
    sc = {k: float(v) for k, v in (s.split("=") for s in a.scores)}
    print(json.dumps(score(sc, a.discipline), indent=2))


if __name__ == "__main__":
    sys.exit(main())
