class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        vector<int> tails;  // tails[i] = smallest end of an increasing subsequence of length i + 1
        for (int x : nums) {
            int lo = 0, hi = tails.size();
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (tails[mid] < x) lo = mid + 1;
                else hi = mid;
            }
            if (lo == (int)tails.size()) tails.push_back(x);
            else tails[lo] = x;
        }
        return tails.size();
    }
};
