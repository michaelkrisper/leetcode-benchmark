public class Solution
{
    public bool CanPartition(int[] nums)
    {
        int total = 0;
        foreach (int x in nums) total += x;
        if (total % 2 != 0) return false;
        int half = total / 2;
        var possible = new bool[half + 1];  // sums of subsets of the numbers so far
        possible[0] = true;
        foreach (int x in nums)
        {
            for (int s = half; s >= x; s--)
            {
                if (possible[s - x]) possible[s] = true;
            }
        }
        return possible[half];
    }
}
