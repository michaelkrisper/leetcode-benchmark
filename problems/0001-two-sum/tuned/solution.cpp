// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
class Solution {
    static constexpr int BITS = 18, MAXN = 10000;

    struct Filter {
        unsigned mul;
        array<unsigned, 1 << (BITS - 5)> words{};

        unsigned slot(int x) const { return (unsigned)x * mul >> (32 - BITS); }
        void add(int x) { words[slot(x) >> 5] |= 1u << (slot(x) & 31); }
        bool has(int x) const { return words[slot(x) >> 5] >> (slot(x) & 31) & 1; }
    };

public:
    vector<int> twoSum(span<const int> nums, int target) {
        array<int, MAXN> cand;
        int m = 0, left = 0;
        Filter first{2654435769u};
        for (int x : nums) first.add(x);
        for (int i = 0; i < (int)nums.size(); ++i) {  // branch-free: keep i if the filter may contain its complement
            cand[m] = i;
            m += first.has(target - nums[i]);
        }

        Filter second{3266489917u};
        for (int i : span(cand).first(m)) second.add(nums[i]);
        for (int i : span(cand).first(m)) {
            cand[left] = i;
            left += second.has(target - nums[i]);
        }

        for (int b = 1; b < left; ++b)
            for (int a = 0; a < b; ++a)
                if (nums[cand[a]] + nums[cand[b]] == target) return {cand[a], cand[b]};
        return {};
    }
};
