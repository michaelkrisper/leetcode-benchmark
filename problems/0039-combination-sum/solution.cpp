class Solution {
    void extend(const vector<int>& candidates, size_t start, int left, vector<int>& path, vector<vector<int>>& res) {
        if (left == 0) {
            res.push_back(path);
            return;
        }
        for (size_t i = start; i < candidates.size() && candidates[i] <= left; ++i) {
            path.push_back(candidates[i]);
            extend(candidates, i, left - candidates[i], path, res);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());
        vector<vector<int>> res;
        vector<int> path;
        extend(candidates, 0, target, path, res);
        return res;
    }
};
