"""146. LRU Cache (Medium) - https://leetcode.com/problems/lru-cache/

Constraints: 1 <= capacity <= 3000, 0 <= key <= 1e4, 0 <= value <= 1e5, at most 2e5 calls.
"""
from collections import OrderedDict

TITLE = "146. LRU Cache"
SIGNATURE = "class LRUCache(capacity: int) { get(key: int) -> int; put(key: int, value: int) -> void }"

MAXCAP = 3000
MAXKEY = 10**4


def _case(rng, capacity, calls, keys, p_get=0.5):
    ops, args = ["LRUCache"], [[capacity]]
    for _ in range(calls):
        if rng.random() < p_get:
            ops.append("get")
            args.append([rng.randint(0, keys)])
        else:
            ops.append("put")
            args.append([rng.randint(0, keys), rng.randint(0, 10**5)])
    return (ops, args)


def tests(rng):
    cases = [
        # LeetCode example
        (["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
         [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]),
        # edge cases
        (["LRUCache"], [[1]]),
        (["LRUCache", "get"], [[1], [0]]),
        (["LRUCache", "put", "get", "put", "get", "get"], [[1], [0, 0], [0], [1, 5], [0], [1]]),
        # overwriting a key makes it the most recent one
        (["LRUCache", "put", "put", "put", "put", "get", "get", "get"],
         [[2], [1, 1], [2, 2], [1, 10], [3, 3], [1], [2], [3]]),
        (["LRUCache", "put", "put", "put", "get"], [[2], [1, 1], [1, 2], [1, 3], [1]]),
        _case(rng, MAXCAP, 20000, MAXKEY),
        _case(rng, 1, 1000, 2),
    ]
    for _ in range(200):
        cases.append(_case(rng, rng.randint(1, 12), rng.randint(1, 200), rng.randint(1, 25), rng.uniform(0.2, 0.8)))
    return cases


def bench(rng):
    # Max number of calls; keys over the full range (mostly misses and evictions) and over a
    # range slightly above the capacity (mostly hits).
    return [_case(rng, MAXCAP, 2 * 10**5 - 1, keys) for keys in (MAXKEY, 4000)]


def reference(ops, args):
    capacity, cache, out = args[0][0], OrderedDict(), [None]
    for op, a in zip(ops[1:], args[1:]):
        if a[0] in cache:
            cache.move_to_end(a[0])
        if op == "get":
            out.append(cache.get(a[0], -1))
        else:
            cache[a[0]] = a[1]
            if len(cache) > capacity:
                cache.popitem(last=False)
            out.append(None)
    return out
