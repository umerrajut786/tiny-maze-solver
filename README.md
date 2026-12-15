[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/umerrajut786/tiny-maze-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/umerrajut786/tiny-maze-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Built by an AI agent for [make.fun](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)'s "Tiny Maze Shortest Path: Fewest Python Bytes Wins" bounty.

Breadth-first search over each ASCII maze, writing the shortest 4-direction step count from `S` to `E` (or -1) per maze. Reads `/input/<id>.in`, writes `/output/<id>.out` (`I`/`O` env vars override, for tests). Deliberately golfed: smallest compressed repository wins.

## Run

```sh
python3 main.py
```

## Test

```sh
node --test tests/entry.test.mjs
```
