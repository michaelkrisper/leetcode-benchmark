// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root = Lc.Flat($)
// @out = $.ToLists()
/// <summary>All levels one after the other and the end of each level.</summary>
public record Levels(int[] Vals, int[] Ends)
{
    public int[][] ToLists() => Ends.Select((end, i) => Vals[(i == 0 ? 0 : Ends[i - 1])..end]).ToArray();
}

public class Solution
{
    public Levels LevelOrder(ReadOnlySpan<FlatNode> tree)
    {
        Span<ushort> depth = stackalloc ushort[2001]; // 0 = no node
        Span<int> start = stackalloc int[2002];
        start.Clear();
        depth[1] = 0;
        int levels = 0;
        for (int i = 1; i < tree.Length; i++)
        {
            int d = depth[i] + 1;
            start[d]++;
            levels = Math.Max(levels, d);
            depth[tree[i].Left] = depth[tree[i].Right] = (ushort)d;
        }
        for (int d = 0; d < levels; d++) start[d + 1] += start[d];
        var res = new Levels(new int[tree.Length - 1], start.Slice(1, levels).ToArray());
        for (int i = 1; i < tree.Length; i++) res.Vals[start[depth[i]]++] = tree[i].Val;
        return res;
    }
}
