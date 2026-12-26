public class Solution
{
    public int MajorityElement(int[] nums)
    {
        int candidate = 0, votes = 0;
        foreach (int x in nums)
        {
            if (votes == 0) candidate = x;
            votes += x == candidate ? 1 : -1;
        }
        return candidate;
    }
}
