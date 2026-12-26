class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        fewest = [amount + 1] * (amount + 1)
        fewest[0] = 0
        for coin in coins:
            for i in range(coin, amount + 1):
                count = fewest[i - coin] + 1
                if count < fewest[i]:
                    fewest[i] = count
        return fewest[amount] if fewest[amount] <= amount else -1
