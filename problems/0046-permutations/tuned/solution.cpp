// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @out = toLists($)
struct Rows {
    vector<uint64_t> rows;  // eight int8_t each, the first len count
    size_t len;
};

vector<vector<int>> toLists(const Rows& r) {
    vector<vector<int>> out;
    for (const uint64_t& row : r.rows) out.emplace_back((const int8_t*)&row, (const int8_t*)&row + r.len);
    return out;
}

class Solution {
public:
    Rows permute(span<const int> nums) {
        int total = 1, size = 1;
        for (size_t k = 2; k <= nums.size(); ++k) total *= k;
        vector<uint64_t> rows(total);
        for (int k = 0; k < (int)nums.size(); ++k) {
            for (int at = k; at >= 0; --at) {  // position of the new number
                uint64_t before = (1ull << 8 * at) - 1, num = (uint64_t)(uint8_t)nums[k] << 8 * at;
                for (int i = 0; i < size; ++i) rows[at * size + i] = (rows[i] & before) | (rows[i] & ~before) << 8 | num;
            }
            size *= k + 1;
        }
        return {move(rows), nums.size()};
    }
};
