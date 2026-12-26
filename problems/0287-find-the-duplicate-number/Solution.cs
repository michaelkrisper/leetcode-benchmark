public class Solution
{
    public int FindDuplicate(int[] nums)
    {
        // i -> nums[i] is a linked list whose cycle starts at the duplicate
        int slow = nums[0];
        int fast = nums[slow];
        while (slow != fast)
        {
            slow = nums[slow];
            fast = nums[nums[fast]];
        }
        slow = 0;
        while (slow != fast)
        {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }
}
