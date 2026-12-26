// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
class Solution {
public:
    int longestConsecutive(span<const int> nums) {
        size_t n = nums.size();
        if (n == 0) return 0;
        auto from = make_unique_for_overwrite<unsigned[]>(n), to = make_unique_for_overwrite<unsigned[]>(n);
        array<array<int, 2048>, 3> count{};
        for (size_t i = 0; i < n; ++i) {
            unsigned x = from[i] = nums[i] ^ 0x80000000;  // negative numbers first
            ++count[0][x & 2047];
            ++count[1][x >> 11 & 2047];
            ++count[2][x >> 22];
        }
        for (int d = 0; d < 3; ++d) {
            auto& at = count[d];
            exclusive_scan(at.begin(), at.end(), at.begin(), 0);
            for (size_t i = 0; i < n; ++i) to[at[from[i] >> 11 * d & 2047]++] = from[i];
            swap(from, to);
        }
        int run = 1, best = 1;
        for (size_t i = 1; i < n; ++i) {
            unsigned diff = from[i] - from[i - 1];
            run = diff > 1 ? 1 : run + diff;
            best = max(best, run);
        }
        return best;
    }
};
