public class Solution
{
    public IList<IList<int>> Permute(int[] nums)
    {
        var res = new List<IList<int>>();
        Place(0, nums, res);
        return res;
    }

    private static void Place(int pos, int[] nums, List<IList<int>> res)
    {
        if (pos == nums.Length)
        {
            res.Add(new List<int>(nums));
            return;
        }
        for (int i = pos; i < nums.Length; i++)
        {
            (nums[pos], nums[i]) = (nums[i], nums[pos]);
            Place(pos + 1, nums, res);
            (nums[pos], nums[i]) = (nums[i], nums[pos]);
        }
    }
}
