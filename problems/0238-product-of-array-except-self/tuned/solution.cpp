// @algo Two runs towards each other in one loop: the CPU computes the product chains from the left and from the right in parallel, then both run to the end
class Solution {
public:
    vector<int> productExceptSelf(span<const int> nums) {
        vector<int> res(nums.size());
        int left = 1, right = 1, i = 0, j = nums.size() - 1;  // products of all numbers before i and after j
        for (; i < j; ++i, --j) {
            res[i] = left;
            res[j] = right;
            left *= nums[i];
            right *= nums[j];
        }
        if (i == j) {
            res[i] = left * right;
            left *= nums[i];
            right *= nums[i++];
            --j;
        }
        for (; j >= 0; ++i, --j) {
            res[i] *= left;
            res[j] *= right;
            left *= nums[i];
            right *= nums[j];
        }
        return res;
    }
};
