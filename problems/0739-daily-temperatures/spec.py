"""739. Daily Temperatures (Medium) - https://leetcode.com/problems/daily-temperatures/

Constraints: 1 <= n <= 1e5, 30 <= temperatures[i] <= 100.
"""
TITLE = "739. Daily Temperatures"
SIGNATURE = "dailyTemperatures(temperatures: int[]) -> int[]"

MAXN = 10**5


def _rand(rng, n, lo=30, hi=100):
    return [rng.randint(lo, hi) for _ in range(n)]


def _falling(rng, n):
    """Falling trend with noise: many days wait on the stack."""
    return [min(100, max(30, 100 - 70 * i // n + rng.randint(-2, 2))) for i in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [73, 74, 75, 71, 69, 72, 76, 73],
        [30, 40, 50, 60],
        [30, 60, 90],
        # edge cases
        [50],
        [50, 50],
        [90, 80, 70],
        [70, 70, 71],
        [89, 62, 70, 58, 47, 47, 46, 76, 100, 70],
        [30] * MAXN,
        [100] + [30] * (MAXN - 1),
        [99] * (MAXN - 1) + [100],
        _rand(rng, MAXN),
        _falling(rng, MAXN),
    ]
    for _ in range(300):
        lo = rng.randint(30, 95)
        cases.append(_rand(rng, rng.randint(1, rng.choice([8, 50, 300])), lo, rng.randint(lo, 100)))
    return [(c,) for c in cases]


def bench(rng):
    return [(_falling(rng, MAXN) if k % 2 else _rand(rng, MAXN),) for k in range(20)]


def reference(temperatures):
    """Backwards, jumping along the answers already known."""
    n = len(temperatures)
    days = [0] * n
    for i in range(n - 2, -1, -1):
        j = i + 1
        while temperatures[j] <= temperatures[i] and days[j]:
            j += days[j]
        if temperatures[j] > temperatures[i]:
            days[i] = j - i
    return days
