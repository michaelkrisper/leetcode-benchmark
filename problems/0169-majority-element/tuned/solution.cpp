// @algo Guesses a random element and counts it with SIMD: two tries are enough on average, because more than half of the elements are equal
class Solution {
    minstd_rand random;

public:
    int majorityElement(span<const int> nums) {
        for (;;) {
            int x = nums[random() % nums.size()];
            unsigned hits = 0;
            for (int y : nums) hits += x == y;
            if (hits > nums.size() / 2) return x;
        }
    }
};
