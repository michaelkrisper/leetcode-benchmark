public class Solution
{
    public IList<IList<int>> Subsets(int[] nums)
    {
        var res = new List<IList<int>>(1 << nums.Length);
        Extend(nums, 0, new List<int>(), res);
        return res;
    }

    private static void Extend(int[] nums, int start, List<int> path, List<IList<int>> res)
    {
        res.Add(new List<int>(path));
        for (int i = start; i < nums.Length; i++)
        {
            path.Add(nums[i]);
            Extend(nums, i + 1, path, res);
            path.RemoveAt(path.Count - 1);
        }
    }
}
