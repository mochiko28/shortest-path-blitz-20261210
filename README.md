# shortest-path-blitz-20261210

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mochiko28/shortest-path-blitz-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mochiko28/shortest-path-blitz-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

This exact Dijkstra-based shortest path solver uses only the Python 3.13 standard library and is tuned for low CPU time. It reads `/input/<id>.in` and writes `/output/<id>.out`.

For large inputs, the solver memory-maps the file and parses edges and queries in bounded chunks. It uses compact graph and query representations where applicable to limit peak memory use. It lazily loads a shared-hub suffix search and uses dedicated kernels for fan-out graphs and long chains.

## Run it

`main.py` and `solver.py` are generated with Python 3.13 from the readable source in `tools/`. Run `python3.13 -B tools/regenerate.py --output-dir .` to regenerate both files.

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
