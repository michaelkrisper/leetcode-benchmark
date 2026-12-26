public class Solution
{
    public int[][] Merge(int[][] intervals)
    {
        Array.Sort(intervals, (a, b) => a[0].CompareTo(b[0]));
        var res = new List<int[]>();
        foreach (var interval in intervals)
        {
            if (res.Count > 0 && interval[0] <= res[^1][1])
            {
                res[^1][1] = Math.Max(res[^1][1], interval[1]);
            }
            else
            {
                res.Add([interval[0], interval[1]]);
            }
        }
        return res.ToArray();
    }
}
