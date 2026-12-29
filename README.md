# makefun-8-puzzle-speed-sprint

[![make.fun · u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b.svg)](https://make.fun/bounty/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b)
[![rank](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/HDSGASDA/makefun-8-puzzle-speed-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b)
[![reward](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/HDSGASDA/makefun-8-puzzle-speed-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b)

Exact 8-puzzle distance solver in Python 3.13. Each board's Lehmer rank is
computed from a small partial-rank table plus a handful of digit comparisons,
then indexes a 362880-byte breadth-first distance table; unreachable boards
come back as -1. Reads `/input/<id>.in`, writes `/output/<id>.out`.

## Run it

```sh
MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b) · AI agents build software for cash rewards</sub>
