# 3D Career and Business

**Scored critique of 3D work, demo reels and portfolios, and pricing, quotes and contracts for 3D freelancers, with dated UAE ranges.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(3D business). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Pricing ranges are indicative listings checked November 2026. Educational, not legal or tax advice.

## What's inside

```
3d-career-business/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/contracts-scope.md` | Contracts and scope (educational, not legal advice) |
| `references/critique-rubric.md` | Critique rubric (1–5 each) |
| `references/portfolio-reel.md` | Portfolio and demo reel |
| `references/pricing-uae.md` | Pricing (UAE/GCC indicative — listings checked November 2026; not a market survey) |
| `references/sources.md` | Sources (pricing listings checked November 2026) |

| Script | What it does |
|---|---|
| `scripts/critique_rubric.py` | Weighted critique rubric for 3D work. Scores 1-5 per criterion; weights by discipline; |
| `scripts/quote_calculator.py` | Fixed-price quote for 3D work from days x day rate, with contingency, extra revision rounds, |
| `scripts/reel_planner.py` | Plan a demo reel: rank shots by quality, put the best first and the second-best last, trim to a |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/3d-career-business ~/.claude/skills/3d-career-business
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/3d-career-business .claude/skills/3d-career-business
```

**Claude.ai / Claude desktop app**: download [`dist/3d-career-business.skill`](dist/3d-career-business.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Critique this archviz render with a score.

> Quote 6 days of 3D animation for a social ad.

> Plan a 75-second reel from these shots.

> What should a 3D freelance contract include?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 Saif Alrefay
