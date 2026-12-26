class Solution {
public:
    int findKthLargest(vector<int>& nums, int k) {
        int target = (int)nums.size() - k;
        int lo = 0, hi = (int)nums.size() - 1;
        while (lo < hi) {
            // Hoare partition around the middle element: sorted or equal values split evenly
            int pivot = nums[lo + (hi - lo) / 2];
            int i = lo, j = hi;
            while (i <= j) {
                while (nums[i] < pivot) ++i;
                while (nums[j] > pivot) --j;
                if (i <= j) swap(nums[i++], nums[j--]);
            }
            if (target <= j) hi = j;
            else if (target >= i) lo = i;
            else break;
        }
        return nums[target];
    }
};
