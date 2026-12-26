public class Solution
{
    public int FindKthLargest(int[] nums, int k)
    {
        int target = nums.Length - k;
        int lo = 0, hi = nums.Length - 1;
        while (lo < hi)
        {
            // Hoare partition around the middle element: sorted or equal values split evenly
            int pivot = nums[lo + (hi - lo) / 2];
            int i = lo, j = hi;
            while (i <= j)
            {
                while (nums[i] < pivot) i++;
                while (nums[j] > pivot) j--;
                if (i <= j)
                {
                    (nums[i], nums[j]) = (nums[j], nums[i]);
                    i++;
                    j--;
                }
            }
            if (target <= j) hi = j;
            else if (target >= i) lo = i;
            else break;
        }
        return nums[target];
    }
}
