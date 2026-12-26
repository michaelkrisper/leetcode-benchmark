class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> counts{{0, 1}};  // how often each prefix sum occurred
        int total = 0, res = 0;
        for (int x : nums) {
            total += x;
            auto it = counts.find(total - k);
            if (it != counts.end()) res += it->second;
            ++counts[total];
        }
        return res;
    }
};
