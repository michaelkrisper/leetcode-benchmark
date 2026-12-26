// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals = $.Select(x => (x[0], x[1])).ToArray()
// @out = $.Select(x => new[] { x.Start, x.End }).ToArray()
public class Solution
{
    public (int Start, int End)[] Merge(ReadOnlySpan<(int Start, int End)> intervals)
    {
        Span<short> reach = stackalloc short[10001]; // furthest end of the intervals with this start, -1 = none
        reach.Fill(-1);
        foreach (var (start, end) in intervals) reach[start] = Math.Max(reach[start], (short)end);
        Span<(int Start, int End)> res = stackalloc (int, int)[reach.Length];
        int count = 0, last = -1;
        for (int start = 0; start < reach.Length; start++)
        {
            int end = reach[start];
            if (end <= last) continue; // none or covered
            if (start > last) res[count++].Start = start;
            res[count - 1].End = last = end;
        }
        return res[..count].ToArray();
    }
}
