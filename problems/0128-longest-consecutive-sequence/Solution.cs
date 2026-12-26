public class Solution
{
    public int LongestConsecutive(int[] nums)
    {
        var seen = new HashSet<int>(nums);
        int best = 0;
        foreach (int x in seen)
        {
            if (seen.Contains(x - 1)) continue;  // not the start of a run
            int end = x + 1;
            while (seen.Contains(end)) end++;
            best = Math.Max(best, end - x);
        }
        return best;
    }
}
