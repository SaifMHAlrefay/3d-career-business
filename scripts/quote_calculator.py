#!/usr/bin/env python3
"""Fixed-price quote for 3D work from days x day rate, with contingency, extra revision rounds,
usage multiplier, rush fee, deposit split and optional UAE VAT (5%, only if VAT-registered).

    python quote_calculator.py --days 6 --rate 1200 --usage social --revisions 2 --vat
    python quote_calculator.py --selftest
Indicative maths, not financial or tax advice.
"""
import argparse
import json
import sys

USAGE = {"internal": 1.0, "social": 1.0, "web": 1.1, "regional-ads": 1.3, "national-ads": 1.5, "buyout": 2.0}


def quote(days, rate, contingency=0.15, included_revisions=2, extra_rounds=0, round_days=0.5,
          usage="social", rush=False, deposit=0.5, vat=False, currency="AED"):
    base = days * rate
    cont = base * contingency
    extra = extra_rounds * round_days * rate
    sub = (base + cont + extra) * USAGE[usage]
    if rush:
        sub *= 1.35
    sub = round(sub / 50) * 50  # tidy number
    v = round(sub * 0.05, 2) if vat else 0.0
    total = sub + v
    return {"currency": currency, "fee_ex_vat": sub, "vat_5pct": v, "total": total,
            "deposit": round(total * deposit, 2), "balance_on_delivery": round(total * (1 - deposit), 2),
            "includes": f"{included_revisions} revision rounds; extra rounds {round_days * rate:.0f} {currency} each",
            "usage": usage, "rush": rush,
            "breakdown": {"work": base, "contingency": round(cont, 2), "extra_revisions": extra}}


def selftest():
    q = quote(6, 1200, usage="social", vat=True)
    assert q["fee_ex_vat"] == 8300 and q["vat_5pct"] == 415 and q["deposit"] == 4357.5, q
    assert quote(6, 1200, usage="buyout")["fee_ex_vat"] > 2 * 8000
    print("selftest ok: 6 days @ AED 1,200 + 15% contingency -> AED 8,300 + 5% VAT, 50% deposit")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--days", type=float, default=1)
    ap.add_argument("--rate", type=float, default=1000)
    ap.add_argument("--usage", choices=list(USAGE), default="social")
    ap.add_argument("--revisions", type=int, default=2)
    ap.add_argument("--extra-rounds", type=int, default=0)
    ap.add_argument("--rush", action="store_true")
    ap.add_argument("--vat", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    print(json.dumps(quote(a.days, a.rate, included_revisions=a.revisions, extra_rounds=a.extra_rounds,
                           usage=a.usage, rush=a.rush, vat=a.vat), indent=2))


if __name__ == "__main__":
    sys.exit(main())
