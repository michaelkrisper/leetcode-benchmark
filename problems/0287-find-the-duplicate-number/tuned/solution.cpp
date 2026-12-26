// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
class Solution {
public:
    int findDuplicate(span<const int> nums) {
        bitset<100001> seen;
        for (int x : nums) {
            if (seen[x]) return x;
            seen[x] = true;
        }
        return 0;
    }
};
