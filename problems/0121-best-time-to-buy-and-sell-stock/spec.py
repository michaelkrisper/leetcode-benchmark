"""121. Best Time to Buy and Sell Stock (Easy) - https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Constraints: 1 <= n <= 1e5, 0 <= prices[i] <= 1e4.
"""
TITLE = "121. Best Time to Buy and Sell Stock"
SIGNATURE = "maxProfit(prices: int[]) -> int"

MAXN = 10**5
MAXP = 10**4


def tests(rng):
    cases = [
        # LeetCode examples
        [7, 1, 5, 3, 6, 4],
        [7, 6, 4, 3, 1],
        # edge cases
        [5],
        [1, 2],
        [2, 1],
        [3, 3, 3],
        [2, 4, 1],
        [2, 4, 1, 2],
        [3, 8, 1, 7],
        [0, MAXP],
        [MAXP, 0],
        [0] * MAXN,
        list(range(MAXP + 1)),
        list(range(MAXP, -1, -1)),
        [MAXP] * (MAXN - 2) + [0, MAXP],
    ]
    for _ in range(250):
        top = rng.choice([2, 20, MAXP])
        cases.append([rng.randint(0, top) for _ in range(rng.randint(1, 200))])
    cases.append([rng.randint(0, MAXP) for _ in range(MAXN)])
    return [(c,) for c in cases]


def bench(rng):
    return [([rng.randint(0, MAXP) for _ in range(MAXN)],) for _ in range(30)]


def reference(prices):
    """For every day the highest price from then on, scanning backwards."""
    best = high = 0
    for p in reversed(prices):
        high = max(high, p)
        best = max(best, high - p)
    return best
