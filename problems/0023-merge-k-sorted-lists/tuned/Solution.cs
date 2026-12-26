// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists = Lists.From($)
// @out = Lc.List($)
/// <summary>All lists one after the other and the end of each list.</summary>
public record Lists(int[] Vals, int[] Ends)
{
    public static Lists From(ListNode[] lists)
    {
        var vals = lists.Select(Lc.Values).ToArray();
        int end = 0;
        return new(vals.SelectMany(v => v).ToArray(), vals.Select(v => end += v.Length).ToArray());
    }
}

public class Solution
{
    const int Lim = 10000;
    static readonly ushort[] counts = new ushort[2 * Lim + 1];

    public int[] MergeKLists(Lists lists)
    {
        foreach (int v in lists.Vals) counts[v + Lim]++;
        var res = new int[lists.Vals.Length];
        int at = 0;
        for (int i = 0; i < counts.Length; i++)
        {
            for (int count = counts[i]; count > 0; count--) res[at++] = i - Lim;
        }
        Array.Clear(counts);
        return res;
    }
}
