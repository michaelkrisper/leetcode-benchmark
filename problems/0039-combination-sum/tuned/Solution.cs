// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @out = Solution.ToLists($)
using System.Numerics;

public class Solution
{
    static readonly ulong[] reach = new ulong[41]; // reach[c]: bit s = s is a sum of candidates >= c
    static readonly sbyte[] found = new sbyte[24 * 150], path = new sbyte[24];

    /// <summary>24 bytes per combination: size, then the values.</summary>
    public sbyte[] CombinationSum(ReadOnlySpan<int> candidates, int target)
    {
        ulong set = 0, sums = 1;
        foreach (int c in candidates) set |= 1UL << c;
        set &= (2UL << target) - 1;
        for (int c = target; c > 1; c--)
        {
            if ((set >> c & 1) == 0) continue;
            for (int s = c; s <= target; s *= 2) sums |= sums << s;
            reach[c] = sums;
        }
        return found.AsSpan(0, Extend(0, 1, set, target)).ToArray();
    }

    static int Extend(int end, int at, ulong candidates, int left)
    {
        for (; candidates != 0; candidates &= candidates - 1)
        {
            int c = BitOperations.TrailingZeroCount(candidates);
            if ((reach[c] >> left & 1) == 0) break;
            if ((reach[c] >> left - c & 1) == 0) continue;
            path[at] = (sbyte)c;
            if (left == c)
            {
                path[0] = (sbyte)at;
                path.AsSpan(0, 24).CopyTo(found.AsSpan(end, 24));
                end += 24;
            }
            else
            {
                end = Extend(end, at + 1, candidates, left - c);
            }
        }
        return end;
    }

    public static int[][] ToLists(sbyte[] combos) =>
        combos.Chunk(24).Select(s => s.Skip(1).Take(s[0]).Select(x => (int)x).ToArray()).ToArray();
}
