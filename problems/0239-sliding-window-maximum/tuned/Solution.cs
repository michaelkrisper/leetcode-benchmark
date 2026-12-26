// @algo SIMD: doubles the window width in each pass (maximum of two half windows), 16 short numbers at once
// @in nums = Array.ConvertAll($, x => (short)x)
// @out = Array.ConvertAll($, x => (int)x)
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;
using System.Runtime.Intrinsics;

public class Solution
{
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    public short[] MaxSlidingWindow(ReadOnlySpan<short> nums, int k)
    {
        Span<short> all = nums.ToArray(); // maximum of the next width numbers
        ref short best = ref MemoryMarshal.GetReference(all);
        int n = all.Length;
        for (int width = 1, step; width < k; width += step)
        {
            step = Math.Min(width, k - width);
            n -= step;
            int i = 0;
            for (; i + 16 <= n; i += 16)
            {
                var next = Vector256.LoadUnsafe(ref best, (nuint)(i + step));
                Vector256.Max(Vector256.LoadUnsafe(ref best, (nuint)i), next).StoreUnsafe(ref best, (nuint)i);
            }
            for (; i < n; i++) all[i] = Math.Max(all[i], all[i + step]);
        }
        return all[..n].ToArray();
    }
}
