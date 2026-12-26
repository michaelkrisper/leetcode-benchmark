class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> seen(nums.begin(), nums.end());
        int best = 0;
        for (int x : seen) {
            if (seen.contains(x - 1)) continue;  // not the start of a run
            int end = x + 1;
            while (seen.contains(end)) ++end;
            best = max(best, end - x);
        }
        return best;
    }
};
