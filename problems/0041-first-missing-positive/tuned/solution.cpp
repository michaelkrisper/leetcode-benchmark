// @algo Ticks off existing numbers in a bit set (12 KB, fits into the L1 cache) instead of moving them around; the first free bit is the answer
class Solution {
public:
    int firstMissingPositive(span<const int> nums) {
        array<uint64_t, 100000 / 64 + 2> seen{};
        unsigned n = nums.size();
        for (int num : nums) {
            unsigned x = min(num - 1u, n + 1);  // too large, zero and negative: the bit after the possible answers
            seen[x / 64] |= 1ull << x % 64;
        }
        for (int w = 0;; ++w) {
            if (~seen[w]) return w * 64 + countr_one(seen[w]) + 1;
        }
    }
};
