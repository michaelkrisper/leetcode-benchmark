public class Solution
{
    public IList<IList<int>> CombinationSum(int[] candidates, int target)
    {
        Array.Sort(candidates);
        var res = new List<IList<int>>();
        Extend(candidates, 0, target, new List<int>(), res);
        return res;
    }

    private static void Extend(int[] candidates, int start, int left, List<int> path, List<IList<int>> res)
    {
        if (left == 0)
        {
            res.Add(new List<int>(path));
            return;
        }
        for (int i = start; i < candidates.Length && candidates[i] <= left; i++)
        {
            path.Add(candidates[i]);
            Extend(candidates, i, left - candidates[i], path, res);
            path.RemoveAt(path.Count - 1);
        }
    }
}
