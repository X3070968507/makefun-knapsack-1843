"""Exact 0/1 knapsack batch solver (make.fun knapsack blitz).

Reads the single batch file in /input/<id>.in and writes one answer per
case to /output/<id>.out.  Per case the cheapest exact method is picked:
all-fit shortcut, DP over capacities, DP over values, meet-in-the-middle
for few usable items, and a Pareto-frontier sweep as fallback.
"""
import os
import sys
from bisect import bisect_right


def cap_dp(items, cap):
    if len(items) > 4 * (cap + 1):
        # At most cap // w items of weight w can ever fit; keep only the
        # most valuable ones of each weight (huge win when n >> cap).
        by_weight = {}
        for w, v in items:
            by_weight.setdefault(w, []).append(v)
        items = []
        for w, values in by_weight.items():
            values.sort(reverse=True)
            items += [(w, v) for v in values[: cap // w]]
    dp = [0] * (cap + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[cap]


def val_dp(items, cap, total_v):
    inf = cap + 1
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for v in range(total_v, -1, -1):
        if dp[v] <= cap:
            return v
    return 0


def subsets(items, cap):
    out = [(0, 0)]
    for w, v in items:
        out += [(wt + w, val + v) for wt, val in out if wt + w <= cap]
    return out


def meet_in_middle(items, cap):
    half = len(items) // 2
    left = subsets(items[:half], cap)
    right = subsets(items[half:], cap)
    right.sort(key=lambda p: (p[0], -p[1]))
    weights = []
    values = []
    best = -1
    for wt, val in right:
        if val > best:
            weights.append(wt)
            values.append(val)
            best = val
    ans = 0
    for wt, val in left:
        i = bisect_right(weights, cap - wt) - 1
        if i >= 0 and val + values[i] > ans:
            ans = val + values[i]
    return ans


def pareto(items, cap):
    # frontier: list of (weight, value), weight asc, value strictly asc
    front = [(0, 0)]
    for w, v in items:
        shifted = [(wt + w, val + v) for wt, val in front if wt + w <= cap]
        merged = []
        i = j = 0
        best = -1
        while i < len(front) or j < len(shifted):
            if j == len(shifted) or (i < len(front) and front[i][0] < shifted[j][0]):
                wt, val = front[i]
                i += 1
            elif i == len(front) or shifted[j][0] < front[i][0]:
                wt, val = shifted[j]
                j += 1
            else:  # same weight: keep the larger value once
                wt, val = front[i][0], max(front[i][1], shifted[j][1])
                i += 1
                j += 1
            if val > best:
                merged.append((wt, val))
                best = val
        front = merged
    return front[-1][1]


def solve_case(items, cap):
    usable = [(w, v) for w, v in items if w <= cap and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= cap:
        return total_v
    n = len(usable)
    cap_cost = n * (cap + 1) if cap <= 4_000_000 else 1 << 62
    val_cost = n * (total_v + 1) if total_v <= 4_000_000 else 1 << 62
    if n <= 34 and (1 << (n // 2 + 1)) < min(cap_cost, val_cost):
        return meet_in_middle(usable, cap)
    if cap_cost <= val_cost and cap_cost <= 6_000_000:
        return cap_dp(usable, cap)
    if val_cost <= 6_000_000:
        return val_dp(usable, cap, total_v)
    if n <= 40:
        return meet_in_middle(usable, cap)
    return pareto(usable, cap)


def solve(data):
    nums = iter(map(int, data.split()))
    try:
        t = next(nums)
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        n = next(nums)
        cap = next(nums)
        items = [(next(nums), next(nums)) for _ in range(n)]
        out.append(str(solve_case(items, cap)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        if names:
            name = sorted(names)[0]
            with open(os.path.join("/input", name), "rb") as fh:
                data = fh.read()
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(solve(data))
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
