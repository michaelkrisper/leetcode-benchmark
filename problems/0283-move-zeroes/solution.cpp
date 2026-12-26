class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        size_t pos = 0;  // where the next non-zero element goes
        for (size_t i = 0; i < nums.size(); ++i) {
            if (nums[i] != 0) swap(nums[i], nums[pos++]);
        }
    }
};
