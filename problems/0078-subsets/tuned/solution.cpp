// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @out = toLists($)
struct Subset {
    int8_t size, vals[15];
};

vector<vector<int>> toLists(const vector<Subset>& subsets) {
    vector<vector<int>> out;
    for (const Subset& s : subsets) out.emplace_back(s.vals, s.vals + s.size);
    return out;
}

class Solution {
public:
    vector<Subset> subsets(span<const int> nums) {
        vector<Subset> res(1ull << nums.size());
        size_t size = 1;
        for (int num : nums) {
            copy_n(res.begin(), size, res.begin() + size);
            for (Subset& s : span(res).subspan(size, size)) s.vals[s.size++] = num;
            size *= 2;
        }
        return res;
    }
};
