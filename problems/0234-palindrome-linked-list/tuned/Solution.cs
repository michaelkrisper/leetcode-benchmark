// @algo The list as one array: compares both ends without waiting for the next pointer (cache misses), no early exit, so SIMD applies
// @in head = Lc.Values($)
using System.Runtime.Intrinsics;

public class Solution
{
    public bool IsPalindrome(ReadOnlySpan<int> list)
    {
        int i = 0;
        var backwards = Vector256.Create(7, 6, 5, 4, 3, 2, 1, 0);
        for (; i + 8 <= list.Length / 2; i += 8)
        {
            var back = Vector256.Create(list.Slice(list.Length - 8 - i, 8));
            if (Vector256.Create(list.Slice(i, 8)) != Vector256.Shuffle(back, backwards)) return false;
        }
        for (; i < list.Length / 2; i++)
        {
            if (list[i] != list[^(i + 1)]) return false;
        }
        return true;
    }
}
