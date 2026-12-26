"""207. Course Schedule (Medium) - https://leetcode.com/problems/course-schedule/

Constraints: 1 <= numCourses <= 2000, 0 <= len(prerequisites) <= 5000, distinct pairs [course, prerequisite].
"""
import functools
import graphlib

TITLE = "207. Course Schedule"
SIGNATURE = "canFinish(numCourses: int, prerequisites: int[][]) -> bool"

MAXN = 2000
MAXE = 5000


def _case(rng, n, e, cycle=0):
    """Random acyclic pairs; cycle > 0 adds a closed walk through that many courses."""
    order = rng.sample(range(n), n)
    e = min(e, n * (n - 1) // 2)
    pairs = set()
    if cycle:
        ring = rng.sample(range(n), cycle)
        pairs = {(ring[i], ring[i - 1]) for i in range(cycle)}
    while len(pairs) < e:
        i, j = sorted(rng.sample(range(n), 2))
        pairs.add((order[j], order[i]))
    pairs = [list(p) for p in sorted(pairs)]
    rng.shuffle(pairs)
    return (n, pairs)


def tests(rng):
    cases = [
        # LeetCode examples
        (2, [[1, 0]]),
        (2, [[1, 0], [0, 1]]),
        # edge cases
        (1, []),
        (5, []),
        (3, [[0, 1], [1, 2], [2, 0]]),
        (3, [[0, 1], [0, 2], [1, 2]]),
        (4, [[2, 3], [3, 2]]),
        (5, [[1, 4], [2, 4], [3, 1], [3, 2]]),
        (20, [[0, 10], [3, 18], [5, 5], [6, 11], [11, 14], [13, 1], [15, 1], [17, 4]]),
        (MAXN, [[i + 1, i] for i in range(MAXN - 1)]),
        (MAXN, [[i, i + 1] for i in range(MAXN - 1)]),
        (MAXN, [[i, (i + 1) % MAXN] for i in range(MAXN)]),
        (MAXN, [[i, 0] for i in range(1, MAXN)]),
        (MAXN, [[0, i] for i in range(1, MAXN)]),
    ]
    for _ in range(250):
        n = rng.randint(2, 30)
        cases.append(_case(rng, n, rng.randint(0, 3 * n), rng.choice([0, rng.randint(2, n)])))
    cases += [_case(rng, MAXN, MAXE), _case(rng, MAXN, MAXE, 10)]
    return cases


def bench(rng):
    # Max size; every fifth graph has a cycle (which does not shorten the counting of in-degrees).
    return [_case(rng, MAXN, MAXE, 5 if k % 5 == 4 else 0) for k in range(150)]


@functools.cache
def _acyclic(n, pairs):
    graph = {v: [] for v in range(n)}
    for course, before in pairs:
        graph[course].append(before)
    try:
        graphlib.TopologicalSorter(graph).prepare()
    except graphlib.CycleError:
        return False
    return True


def check(args, got):
    n, pairs = args
    want = _acyclic(n, tuple(map(tuple, pairs)))
    return got is want or f"expected {want}"
