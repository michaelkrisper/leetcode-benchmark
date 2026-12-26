class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int best = nums[0];
        int hi = 1, lo = 1;  // largest and smallest product of a subarray ending here
        for (int x : nums) {
            if (x < 0) swap(hi, lo);
            hi = max(x, hi * x);
            lo = min(x, lo * x);
            best = max(best, hi);
        }
        return best;
    }
};
