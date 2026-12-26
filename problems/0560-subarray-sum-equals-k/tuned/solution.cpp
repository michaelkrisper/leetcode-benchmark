// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
class Solution {
public:
    int subarraySum(span<const int> nums, int k) {
        static vector<uint16_t> table;  // kept between calls
        int lo = 0, hi = 0, sum = 0, res = 0;
        for (int x : nums) {
            sum += x;
            lo = min(lo, sum);
            hi = max(hi, sum);
        }
        if (abs(k) > hi - lo) return 0;
        table.assign(hi - lo + abs(k) + 1, 0);
        uint16_t* starts = table.data() - lo + max(-k, 0);  // starts[s + k]: earlier prefix sums equal to s
        starts[k] = 1;
        sum = 0;
        for (int x : nums) {
            sum += x;
            res += starts[sum];
            ++starts[sum + k];
        }
        return res;
    }
};
