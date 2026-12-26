// @algo Values as a bit set: for each a the mirrored set is shifted and combined with the original, so one step checks 64 (256 with SIMD) values of b at once; triplets one after the other in one array
// @out = Solution.ToLists($)
using System.Numerics;
using System.Runtime.Intrinsics;

public class Solution
{
    const int Lim = 100000, Words = 2 * Lim / 64 + 6;
    static readonly byte[] counts = new byte[2 * Lim + 1]; // of each value, at most 3
    static readonly ulong[] has = new ulong[Words], mirror = new ulong[Words]; // bit v + Lim and bit Lim - v + 64: value v exists

    /// <summary>Three numbers per triplet.</summary>
    public int[] ThreeSum(ReadOnlySpan<int> nums)
    {
        foreach (int v in nums)
        {
            int x = v + Lim, y = Lim - v + 64;
            if (counts[x] < 3) counts[x]++;
            has[x / 64] |= 1UL << x;
            mirror[y / 64] |= 1UL << y;
        }
        var res = new List<int>();
        if (counts[Lim] == 3) res.AddRange([0, 0, 0]);
        for (int w = 0; w <= Lim / 64; w++)
        {
            for (ulong m = has[w]; m != 0; m &= m - 1)
            {
                int a = w * 64 + BitOperations.TrailingZeroCount(m) - Lim;
                if (a >= 0) break;
                if (counts[a + Lim] > 1 && -2 * a <= Lim && counts[Lim - 2 * a] > 0) res.AddRange([a, a, -2 * a]);
                if (a % 2 == 0 && counts[Lim - a / 2] > 1) res.AddRange([a, -a / 2, -a / 2]);
                Match(a, res);
            }
        }
        foreach (int v in nums) counts[v + Lim] = 0;
        Array.Clear(has);
        Array.Clear(mirror);
        return res.ToArray();
    }

    /// <summary>a &lt; b &lt; c: b exists if bit x = b + Lim is set, c = -a - b if bit x + a + 64 of the mirror is set.</summary>
    static void Match(int a, List<int> res)
    {
        int low = Math.Max(a + 1, -Lim - a) + Lim, high = (-a - 1) / 2 + Lim;
        int first = low / 64, from = first * 64 + a + 64, shift = from % 64;
        ref ulong bs = ref has[first], cs = ref mirror[from / 64];
        for (int i = 0; i <= high / 64 - first; i += 4)
        {
            var c = Vector256.LoadUnsafe(ref cs, (nuint)i) >>> shift | Vector256.LoadUnsafe(ref cs, (nuint)i + 1) << 1 << 63 - shift;
            var hits = Vector256.LoadUnsafe(ref bs, (nuint)i) & c;
            if (hits == Vector256<ulong>.Zero) continue;
            for (int k = 0; k < 4; k++)
            {
                for (ulong h = hits[k]; h != 0; h &= h - 1)
                {
                    int x = (first + i + k) * 64 + BitOperations.TrailingZeroCount(h);
                    if (low <= x && x <= high) res.AddRange([a, x - Lim, Lim - a - x]);
                }
            }
        }
    }

    public static int[][] ToLists(int[] triplets) => triplets.Chunk(3).ToArray();
}
