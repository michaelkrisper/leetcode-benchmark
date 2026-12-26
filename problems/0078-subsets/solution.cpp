class Solution {
    void extend(const vector<int>& nums, size_t start, vector<int>& path, vector<vector<int>>& res) {
        res.push_back(path);
        for (size_t i = start; i < nums.size(); ++i) {
            path.push_back(nums[i]);
            extend(nums, i + 1, path, res);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<vector<int>> res;
        res.reserve(1 << nums.size());
        vector<int> path;
        extend(nums, 0, path, res);
        return res;
    }
};
