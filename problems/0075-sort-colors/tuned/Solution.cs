// @algo Counts the three values without branches and refills the array instead of swapping elements
using System.Numerics;

public class Solution
{
    public void SortColors(int[] nums)
    {
        var bits = Vector<int>.Zero;
        int sum = 0, twos = 0, i = 0;
        var twos8 = Vector<int>.Zero;
        for (; i <= nums.Length - Vector<int>.Count; i += Vector<int>.Count)
        {
            var x = new Vector<int>(nums, i);
            bits += x;
            twos8 += x >> 1;
        }
        for (; i < nums.Length; i++)
        {
            sum += nums[i];
            twos += nums[i] >> 1;
        }
        sum += Vector.Sum(bits);
        twos += Vector.Sum(twos8);
        int ones = sum - 2 * twos, zeros = nums.Length - ones - twos;
        nums.AsSpan(0, zeros).Clear();
        nums.AsSpan(zeros, ones).Fill(1);
        nums.AsSpan(zeros + ones).Fill(2);
    }
}
