class Solution {
    void place(size_t pos, vector<int>& nums, vector<vector<int>>& res) {
        if (pos == nums.size()) {
            res.push_back(nums);
            return;
        }
        for (size_t i = pos; i < nums.size(); ++i) {
            swap(nums[pos], nums[i]);
            place(pos + 1, nums, res);
            swap(nums[pos], nums[i]);
        }
    }

public:
    vector<vector<int>> permute(vector<int>& nums) {
        vector<vector<int>> res;
        place(0, nums, res);
        return res;
    }
};
