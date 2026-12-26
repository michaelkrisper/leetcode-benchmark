// @algo All reachable sums as a bitset: "+ x" is a shift by x bits, one machine word handles 64 sums at once
class Solution {
public:
    bool canPartition(span<const int> nums) {
        int total = reduce(nums.begin(), nums.end());
        if (total % 2) return false;
        bitset<10001> sums(1);  // bit s: s is a sum of a subset
        for (int x : nums) sums |= sums << x;
        return sums[total / 2];
    }
};
