// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
using System.Runtime.CompilerServices;

public class Solution
{
    const int Bits = 18, Words = 1 << (Bits - 5);
    const uint Mul1 = 2654435769, Mul2 = 3266489917;

    [MethodImpl(MethodImplOptions.AggressiveOptimization), SkipLocalsInit]
    public unsafe int[] TwoSum(ReadOnlySpan<int> numbers, int target)
    {
        uint* filter = stackalloc uint[Words];
        int* cand = stackalloc int[numbers.Length];
        int n = numbers.Length, m = 0, left = 0;
        fixed (int* nums = numbers)
        {
            new Span<uint>(filter, Words).Clear();
            for (int i = 0; i < n; i++)
            {
                uint h = (uint)nums[i] * Mul1 >> (32 - Bits);
                filter[h >> 5] |= 1u << (int)(h & 31);
            }
            for (int i = 0; i < n; i++) // branch-free: keep i if the filter may contain its complement
            {
                uint h = (uint)(target - nums[i]) * Mul1 >> (32 - Bits);
                cand[m] = i;
                m += (int)(filter[h >> 5] >> (int)(h & 31) & 1);
            }

            new Span<uint>(filter, Words).Clear();
            for (int k = 0; k < m; k++)
            {
                uint h = (uint)nums[cand[k]] * Mul2 >> (32 - Bits);
                filter[h >> 5] |= 1u << (int)(h & 31);
            }
            for (int k = 0; k < m; k++)
            {
                uint h = (uint)(target - nums[cand[k]]) * Mul2 >> (32 - Bits);
                cand[left] = cand[k];
                left += (int)(filter[h >> 5] >> (int)(h & 31) & 1);
            }

            for (int b = 1; b < left; b++)
                for (int a = 0; a < b; a++)
                    if (nums[cand[a]] + nums[cand[b]] == target) return [cand[a], cand[b]];
        }
        return [];
    }
}
