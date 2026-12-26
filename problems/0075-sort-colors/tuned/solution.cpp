// @algo Counts the three values without branches and refills the array instead of swapping elements
class Solution {
public:
    void sortColors(vector<int>& nums) {
        int ones = 0, twos = 0, n = nums.size();
        for (int x : nums) ones += x & 1, twos += x >> 1;
        int zeros = n - ones - twos;
        for (int i = 0; i < n; ++i) nums[i] = (i >= zeros) + (i >= zeros + ones);
    }
};
