// @algo Same as the normal solution: the compiler turns the loop into SIMD with four AVX2 registers by itself
class Solution {
public:
    int singleNumber(span<const int> nums) {
        int res = 0;
        for (int x : nums) res ^= x;
        return res;
    }
};
