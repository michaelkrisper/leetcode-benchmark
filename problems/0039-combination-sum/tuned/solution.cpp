// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @out = toLists($)
struct Combo {
    int8_t size, vals[23];
};

vector<vector<int>> toLists(const vector<Combo>& combos) {
    vector<vector<int>> out;
    for (const Combo& c : combos) out.emplace_back(c.vals, c.vals + c.size);
    return out;
}

class Solution {
    array<uint64_t, 41> reach;  // reach[c]: bit s = s is a sum of candidates >= c

    void extend(vector<Combo>& res, Combo& path, uint64_t candidates, int left) {
        for (; candidates; candidates &= candidates - 1) {
            int c = countr_zero(candidates);
            if (!(reach[c] >> left & 1)) return;
            if (!(reach[c] >> (left - c) & 1)) continue;
            path.vals[path.size++] = c;
            if (left == c) res.push_back(path);
            else extend(res, path, candidates, left - c);
            --path.size;
        }
    }

public:
    vector<Combo> combinationSum(span<const int> candidates, int target) {
        uint64_t set = 0, sums = 1;
        for (int c : candidates) set |= 1ull << c;
        set &= (2ull << target) - 1;
        for (int c = target; c > 1; --c) {
            if (!(set >> c & 1)) continue;
            for (int s = c; s <= target; s *= 2) sums |= sums << s;
            reach[c] = sums;
        }
        vector<Combo> res;
        res.reserve(150);
        Combo path{};
        extend(res, path, set, target);
        return res;
    }
};
