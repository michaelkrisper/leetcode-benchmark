"""39. Combination Sum (Medium) - https://leetcode.com/problems/combination-sum/

Constraints: 1 <= n <= 30, 2 <= candidates[i] <= 40, distinct, 1 <= target <= 40, fewer than 150
combinations. Any order of combinations and within a combination is accepted.
"""
import functools

TITLE = "39. Combination Sum"
SIGNATURE = "combinationSum(candidates: int[], target: int) -> list<list<int>>"

LIMIT = 150


def _count(candidates, target):
    ways = [1] + [0] * target
    for c in candidates:
        for t in range(c, target + 1):
            ways[t] += ways[t - c]
    return ways[target]


def _case(rng, n, target, least=0):
    """Random candidates with least <= number of combinations < 150."""
    while True:
        candidates = rng.sample(range(2, 41), n)
        if least <= _count(candidates, target) < LIMIT:
            return (candidates, target)


def tests(rng):
    cases = [
        # LeetCode examples
        ([2, 3, 6, 7], 7),
        ([2, 3, 5], 8),
        ([2], 1),
        # edge cases
        ([2], 2),
        ([2], 40),
        ([2], 39),
        ([40], 40),
        ([7, 3, 2], 18),
        ([40, 39, 38], 37),
        (list(range(40, 10, -1)), 40),
        (list(range(2, 32)), 12),
    ]
    for _ in range(200):
        cases.append(_case(rng, rng.randint(1, 12), rng.randint(1, 40)))
    assert all(_count(*c) < LIMIT for c in cases)
    return cases


def bench(rng):
    # Largest target with 75 to 149 combinations, i.e. close to the guaranteed maximum.
    return [_case(rng, rng.randint(6, 14), 40, LIMIT // 2) for _ in range(500)]


@functools.cache
def _all(candidates, target):
    """Bottom-up: combinations of every sum, candidate by candidate."""
    combos = [[()]] + [[] for _ in range(target)]
    for c in sorted(candidates):
        for t in range(c, target + 1):
            combos[t] = combos[t] + [x + (c,) for x in combos[t - c]]
    return sorted(combos[target])


def check(args, got):
    candidates, target = args
    if not (isinstance(got, list) and all(isinstance(c, list) and all(type(x) is int for x in c) for c in got)):
        return "expected a list of int lists"
    want = _all(tuple(candidates), target)
    return sorted(tuple(sorted(c)) for c in got) == want or f"expected {len(want)} combinations {want[:3]}..."
