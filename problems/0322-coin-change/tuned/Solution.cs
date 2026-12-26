// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
public class Solution
{
    public int CoinChange(ReadOnlySpan<int> coins, int amount)
    {
        if (amount == 0) return 0;
        Span<ulong> reach = stackalloc ulong[amount / 64 + 1], next = stackalloc ulong[amount / 64 + 1];
        reach[0] = 1; // bit a: amount a is possible with at most n coins
        for (int n = 1; ; n++)
        {
            reach.CopyTo(next);
            foreach (int coin in coins)
            {
                if (coin > amount) continue;
                int shift = coin % 64;
                var target = next[(coin / 64)..];
                var from = reach[..target.Length];
                ulong prev = 0;
                for (int w = 0; w < from.Length; w++)
                {
                    ulong r = from[w];
                    target[w] |= r << shift | prev >> 1 >> (63 - shift);
                    prev = r;
                }
            }
            if ((next[amount / 64] >> amount % 64 & 1) != 0) return n;
            if (next.SequenceEqual(reach)) return -1;
            next.CopyTo(reach);
        }
    }
}
