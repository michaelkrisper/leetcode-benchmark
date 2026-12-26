// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @out = Solution.ToLists($)
public class Solution
{
    /// <summary>16 bytes per subset: size, then the values.</summary>
    public sbyte[] Subsets(ReadOnlySpan<int> nums)
    {
        var res = new sbyte[16 << nums.Length];
        int size = 16;
        foreach (int num in nums)
        {
            var with = res.AsSpan(size, size);
            res.AsSpan(0, size).CopyTo(with);
            for (int i = 0; i < with.Length; i += 16) with[i + ++with[i]] = (sbyte)num;
            size *= 2;
        }
        return res;
    }

    public static int[][] ToLists(sbyte[] subsets) =>
        subsets.Chunk(16).Select(s => s.Skip(1).Take(s[0]).Select(x => (int)x).ToArray()).ToArray();
}
