public class Solution
{
    public int CoinChange(int[] coins, int amount)
    {
        Span<int> fewest = stackalloc int[amount + 1];
        fewest.Fill(amount + 1);
        fewest[0] = 0;
        foreach (int coin in coins)
        {
            for (int i = coin; i <= amount; i++) fewest[i] = Math.Min(fewest[i], fewest[i - coin] + 1);
        }
        return fewest[amount] <= amount ? fewest[amount] : -1;
    }
}
