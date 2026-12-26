class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> counts;
        for (int x : nums) ++counts[x];
        vector<vector<int>> buckets(nums.size() + 1);  // values by frequency
        for (auto [x, count] : counts) buckets[count].push_back(x);
        vector<int> res;
        for (int count = nums.size(); (int)res.size() < k; --count) {
            res.insert(res.end(), buckets[count].begin(), buckets[count].end());
        }
        return res;
    }
};
