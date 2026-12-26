public class Solution
{
    public int[] MaxSlidingWindow(int[] nums, int k)
    {
        var window = new int[nums.Length];  // indices with decreasing values, the front is the maximum
        int head = 0, tail = 0;
        var res = new int[nums.Length - k + 1];
        for (int i = 0; i < nums.Length; i++)
        {
            while (tail > head && nums[window[tail - 1]] <= nums[i]) tail--;
            window[tail++] = i;
            if (window[head] == i - k) head++;
            if (i >= k - 1) res[i - k + 1] = nums[window[head]];
        }
        return res;
    }
}
