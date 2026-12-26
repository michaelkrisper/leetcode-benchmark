// @algo Counting instead of sorting: first 157 coarse classes, then only the class with the result in detail
class Solution {
public:
    int findKthLargest(span<const int> nums, int k) {
        constexpr int LIMIT = 10000;
        array<int, LIMIT * 2 / 128 + 1> classes{};
        array<int, 128> exact{};
        for (int x : nums) ++classes[(unsigned)(x + LIMIT) / 128];
        int c = classes.size() - 1, v = 127;
        while (classes[c] < k) k -= classes[c--];
        int least = 128 * c - LIMIT;
        for (int x : nums) {
            unsigned offset = x - least;
            if (offset < 128) ++exact[offset];
        }
        while (exact[v] < k) k -= exact[v--];
        return least + v;
    }
};
