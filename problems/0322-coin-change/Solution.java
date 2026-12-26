class Solution {
    public int coinChange(int[] coins, int amount) {
        var fewest = new int[amount + 1];
        Arrays.fill(fewest, amount + 1);
        fewest[0] = 0;
        for (int coin : coins) {
            for (int i = coin; i <= amount; i++) fewest[i] = Math.min(fewest[i], fewest[i - coin] + 1);
        }
        return fewest[amount] <= amount ? fewest[amount] : -1;
    }
}
