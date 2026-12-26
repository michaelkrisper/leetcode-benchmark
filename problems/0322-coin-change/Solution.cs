public class Solution
{
    public int CoinChange(int[] coins, int amount)
    {
        var fewest = new int[amount + 1];
        Array.Fill(fewest, amount + 1);
        fewest[0] = 0;
        foreach (int coin in coins)
        {
            for (int i = coin; i <= amount; i++) fewest[i] = Math.Min(fewest[i], fewest[i - coin] + 1);
        }
        return fewest[amount] <= amount ? fewest[amount] : -1;
    }
}
