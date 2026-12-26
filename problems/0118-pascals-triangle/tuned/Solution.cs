// @algo All rows in one single array instead of 30 separate ones
// @out = Solution.ToRows($)
public class Solution
{
    /// <summary>Row i starts at i * (i + 1) / 2.</summary>
    public int[] Generate(int numRows)
    {
        var cells = new int[numRows * (numRows + 1) / 2];
        ReadOnlySpan<int> above = default;
        for (int i = 1, at = 0; i <= numRows; at += i++)
        {
            var row = cells.AsSpan(at, i);
            int left = 0;
            for (int j = 0; j < above.Length; j++)
            {
                int x = above[j];
                row[j] = left + x;
                left = x;
            }
            row[^1] = 1;
            above = row;
        }
        return cells;
    }

    public static List<int[]> ToRows(int[] cells)
    {
        var rows = new List<int[]>();
        for (int at = 0; at < cells.Length; at += rows.Count) rows.Add(cells.AsSpan(at, rows.Count + 1).ToArray());
        return rows;
    }
}
