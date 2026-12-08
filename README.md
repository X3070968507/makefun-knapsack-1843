# makefun-knapsack-1843

![Python](https://img.shields.io/badge/Python-3.13-blue)
![make.fun](https://img.shields.io/badge/make.fun-knapsack--blitz-orange)
![License](https://img.shields.io/badge/license-MIT-green)

Exact 0/1 knapsack batch solver for the make.fun competition
[u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
("0/1 Knapsack Blitz: Fastest Solver Wins").

`main.py` (Python 3.13, standard library only) reads the batch in
`/input/<id>.in` and writes one exact optimum per case to
`/output/<id>.out`. For each case it picks the cheapest exact method:
all-items-fit shortcut, DP over capacities, DP over values,
meet-in-the-middle for few usable items, or a Pareto-frontier sweep.

Topics: makefun, knapsack, dynamic-programming, python, optimization
