public class Solution
{
    public IList<IList<int>> Generate(int numRows)
    {
        var res = new List<IList<int>>(numRows);
        for (int i = 0; i < numRows; i++)
        {
            var row = new int[i + 1];
            row[0] = row[i] = 1;
            for (int j = 1; j < i; j++) row[j] = res[i - 1][j - 1] + res[i - 1][j];
            res.Add(row);
        }
        return res;
    }
}
