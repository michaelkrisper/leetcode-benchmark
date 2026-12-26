class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2) return false;
        int half = total / 2;
        vector<char> possible(half + 1);  // sums of subsets of the numbers so far
        possible[0] = true;
        for (int x : nums) {
            for (int s = half; s >= x; --s) {
                if (possible[s - x]) possible[s] = true;
            }
        }
        return possible[half];
    }
};
