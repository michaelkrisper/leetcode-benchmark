# @algo The amounts reachable with n coins as one big integer: one more coin is a shift by its value
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if not amount:
            return 0
        coins = [c for c in coins if c <= amount]
        full = (2 << amount) - 1
        reach = 1  # bit a: amount a is possible with at most n coins
        for n in count(1):
            more = reach
            for c in coins:
                more |= reach << c
            more &= full
            if more >> amount:
                return n
            if more == reach:
                return -1
            reach = more
