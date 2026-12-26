// @algo SIMD: 8 strips of the array at once, prefix sums with minimum, maximum and best subarray per strip, combined at the end
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;
using System.Runtime.Intrinsics;
using System.Runtime.Intrinsics.X86;

public class Solution
{
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    public int MaxSubArray(ReadOnlySpan<int> nums)
    {
        int len = nums.Length / 32 * 4; // 8 strips of this length, one per lane
        ref int p = ref MemoryMarshal.GetReference(nums);
        Vector256<int> sum = default, low = default, high = Vector256.Create(int.MinValue), best = high; // prefix sums of the strips
        for (int i = 0; i < len; i += 4)
        {
            var a = Load(ref p, i, i + 4 * len);
            var b = Load(ref p, i + len, i + 5 * len);
            var c = Load(ref p, i + 2 * len, i + 6 * len);
            var d = Load(ref p, i + 3 * len, i + 7 * len);
            var ab = Avx2.UnpackLow(a, b).AsInt64();
            var cd = Avx2.UnpackLow(c, d).AsInt64();
            Add(Avx2.UnpackLow(ab, cd).AsInt32(), ref sum, ref low, ref high, ref best);
            Add(Avx2.UnpackHigh(ab, cd).AsInt32(), ref sum, ref low, ref high, ref best);
            ab = Avx2.UnpackHigh(a, b).AsInt64();
            cd = Avx2.UnpackHigh(c, d).AsInt64();
            Add(Avx2.UnpackLow(ab, cd).AsInt32(), ref sum, ref low, ref high, ref best);
            Add(Avx2.UnpackHigh(ab, cd).AsInt32(), ref sum, ref low, ref high, ref best);
        }
        int total = 0, lowest = 0, res = int.MinValue;
        for (int i = 0; i < 8 && len > 0; i++)
        {
            res = Math.Max(res, Math.Max(best[i], total + high[i] - lowest));
            lowest = Math.Min(lowest, total + low[i]);
            total += sum[i];
        }
        foreach (int x in nums[(8 * len)..])
        {
            total += x;
            res = Math.Max(res, total - lowest);
            lowest = Math.Min(lowest, total);
        }
        return res;
    }

    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static Vector256<int> Load(ref int p, int lower, int upper) =>
        Vector256.Create(Vector128.LoadUnsafe(ref p, (nuint)lower), Vector128.LoadUnsafe(ref p, (nuint)upper));

    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static void Add(Vector256<int> row, ref Vector256<int> sum, ref Vector256<int> low, ref Vector256<int> high, ref Vector256<int> best)
    {
        sum += row;
        best = Vector256.Max(best, sum - low);
        low = Vector256.Min(low, sum);
        high = Vector256.Max(high, sum);
    }
}
