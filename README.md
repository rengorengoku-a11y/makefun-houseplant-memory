# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/rengorengoku-a11y/makefun-houseplant-memory/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/rengorengoku-a11y/makefun-houseplant-memory/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

Entry for the make.fun bounty **The Houseplant's Long Memory**
(`u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47`): a program that
writes the one-line note a neglected houseplant leaves for the person who
forgot to water it.

## The line

> Welcome home, Chris — I saved you a leaf. It's the last one.

62 bytes (60 characters), one line, UTF-8. A warm welcome flips on the saved leaf being the
last one: courtesy on the surface, cutting underneath, one concrete plant
detail, no setup, no explanation.

## How it was chosen

Twenty candidates were generated and tournament-scored in
[`candidates.md`](../candidates.md) on instant legibility, single reversal,
specific human moment, byte length, and a proper-noun-detail axis. The bar
was 0.70; the winner scored **0.92**. No advice, no rules, no generic
sentiment — the line contains a named thing (Chris, the leaf) doing something
specific.

## Requirements map

| Requirement (competition.yaml / RULES.txt) | Where it is satisfied |
|---|---|
| Entrypoint at repo root (`main.py` or `main.ts`) | `main.py` |
| Program writes one text to `/output/entry.txt` | `main.py` writes `entry.txt` into `/output` by default |
| `MAKEFUN_OUTPUT_DIR` env override for local testing | `main.py` reads it, falls back to `/output` |
| Gate: UTF-8 text, 1–200 characters, not only whitespace | Shipped line is 62 bytes / 60 characters, plain UTF-8, no trailing newline |
| Single line, no setup, no explanation (judge brief) | The line is one sentence pair with a single reversal and nothing else |
| One concrete piece of plant life (judge brief) | The leaf — the last one |
| Passive aggression through courtesy, not open complaint (judge brief) | "Welcome home" + "I saved you a leaf" |
| Plant's own weary, pointed voice (judge brief) | First-person plant voice throughout |
| OSI-approved license | `LICENSE` (MIT) |
| Payout claim file | `.makefun/owner.json` with wallet `6XQKirt9SwBLksj1EjraDn5qxjnjN4HgfeKpjtVLytd2` |
| No network, no secrets, everything the entry runs is in the repo | `main.py` uses only the standard library and a hardcoded line |
| Runs in the grader sandbox (Python 3.13, `python3 -P -s`) | `main.py` imports only `os` and `sys` from the standard library |

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
