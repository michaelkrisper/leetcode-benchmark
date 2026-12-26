"""295. Find Median from Data Stream (Hard) - https://leetcode.com/problems/find-median-from-data-stream/

Constraints: -1e5 <= num <= 1e5, findMedian only after at least one addNum, at most 5e4 calls.
"""
import bisect

TITLE = "295. Find Median from Data Stream"
SIGNATURE = "class MedianFinder() { addNum(num: int) -> void; findMedian() -> double }"

LIM = 10**5
MAXCALLS = 5 * 10**4


def _case(nums, rng, p_find=0.5):
    ops, args = ["MedianFinder"], [[]]
    for x in nums:
        ops.append("addNum")
        args.append([x])
        if rng.random() < p_find:
            ops.append("findMedian")
            args.append([])
    return (ops, args)


def tests(rng):
    cases = [
        # LeetCode example
        (["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"], [[], [1], [2], [], [3], []]),
        # edge cases
        (["MedianFinder"], [[]]),
        _case([0], rng, 1),
        _case([-1, -2, -3, -4, -5], rng, 1),
        _case([5, 5, 5, 5], rng, 1),
        _case([-LIM, LIM, LIM, -LIM], rng, 1),
        _case([1, 2], rng, 1),
        _case([-1, -2], rng, 1),
        _case(range(500), rng, 1),
        _case(range(500, 0, -1), rng, 1),
        _case([rng.randint(-LIM, LIM) for _ in range(20000)], rng),
    ]
    for _ in range(200):
        span = rng.choice([1, 10, LIM])
        cases.append(_case([rng.randint(-span, span) for _ in range(rng.randint(1, 150))], rng, rng.random()))
    return cases


def bench(rng):
    # Max number of calls, one findMedian after every addNum; random, rising and falling numbers.
    n = MAXCALLS // 2 - 1
    streams = [[rng.randint(-LIM, LIM) for _ in range(n)] for _ in range(3)]
    streams += [sorted(streams[0]), sorted(streams[1], reverse=True)]
    return [_case(nums, rng, 1) for nums in streams]


def reference(ops, args):
    """Sorted list."""
    nums, out = [], []
    for op, a in zip(ops, args):
        res = None
        if op == "addNum":
            bisect.insort(nums, a[0])
        elif op == "findMedian":
            n = len(nums)
            res = (nums[(n - 1) // 2] + nums[n // 2]) / 2
        out.append(res)
    return out
