"""322. Coin Change (Medium) - https://leetcode.com/problems/coin-change/

Constraints: 1 <= len(coins) <= 12, 1 <= coins[i] <= 2^31 - 1, 0 <= amount <= 1e4.
"""
TITLE = "322. Coin Change"
SIGNATURE = "coinChange(coins: int[], amount: int) -> int"

MAXA = 10**4
MAXC = 2**31 - 1


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 2, 5], 11),
        ([2], 3),
        ([1], 0),
        # edge cases
        ([1], 1),
        ([1], MAXA),
        ([2], MAXA),
        ([2], MAXA - 1),
        ([MAXC], 2),
        ([MAXC, 1], MAXA),
        ([5], 0),
        ([7], 6),
        ([1, 3, 4], 6),
        ([186, 419, 83, 408], 6249),
        ([411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422], 9864),
        ([10**4], 10**4),
        ([3, 7, 405, 436], 8839),
    ]
    for _ in range(300):
        top = rng.choice([5, 30, 500, MAXC])
        coins = list({rng.randint(1, top) for _ in range(rng.randint(1, 12))})
        cases.append((coins, rng.randint(0, rng.choice([20, 200, 2000]))))
    return cases


def bench(rng):
    # 12 coins, largest amounts; every fifth case has only even coins and an odd amount (no solution).
    cases = []
    for k in range(20):
        coins = rng.sample(range(2, 500, 2) if k % 5 == 4 else range(1, 500), 12)
        cases.append((coins, MAXA - 1 - 2 * k))
    return cases


def reference(coins, amount):
    """Set of sums reachable with at most t coins as the bits of an integer."""
    mask = (1 << (amount + 1)) - 1
    coins = [c for c in coins if c <= amount]
    reach, t = 1, 0
    while not reach >> amount & 1:
        new = reach
        for c in coins:
            new |= reach << c
        new &= mask
        if new == reach:
            return -1
        reach, t = new, t + 1
    return t
