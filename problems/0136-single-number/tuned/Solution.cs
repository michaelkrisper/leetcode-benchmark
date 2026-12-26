// @algo XOR with SIMD: 32 numbers per step in four AVX2 registers (Vector256)
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;
using System.Runtime.Intrinsics;

public class Solution
{
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    public int SingleNumber(ReadOnlySpan<int> nums)
    {
        Vector256<int> a = default, b = default, c = default, d = default;
        ref int p = ref MemoryMarshal.GetReference(nums);
        int i = 0;
        for (; i + 32 <= nums.Length; i += 32)
        {
            a ^= Vector256.LoadUnsafe(ref p, (nuint)i);
            b ^= Vector256.LoadUnsafe(ref p, (nuint)i + 8);
            c ^= Vector256.LoadUnsafe(ref p, (nuint)i + 16);
            d ^= Vector256.LoadUnsafe(ref p, (nuint)i + 24);
        }
        a ^= b ^ c ^ d;
        int res = 0;
        for (int k = 0; k < 8; k++) res ^= a[k];
        for (; i < nums.Length; i++) res ^= nums[i];
        return res;
    }
}
