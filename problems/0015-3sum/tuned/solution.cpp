// @algo Values as a bit set: for each a the mirrored set is shifted and combined with the original, so one step checks 64 (256 with SIMD) values of b at once; triplets one after the other in one array
// @out = toLists($)
using Triplet = array<int, 3>;

vector<vector<int>> toLists(const vector<Triplet>& triplets) {
    vector<vector<int>> out;
    for (const Triplet& t : triplets) out.emplace_back(t.begin(), t.end());
    return out;
}

class Solution {
    static constexpr int LIM = 100000, WORDS = 2 * LIM / 64 + 2, BLOCK = 8;
    array<unsigned char, 2 * LIM + 1> counts{};                                // of each value, at most 3
    array<uint64_t, WORDS + BLOCK + 2> has{}, mirror{};  // bit v + LIM and bit LIM - v + 64: value v exists

public:
    vector<Triplet> threeSum(span<const int> nums) {
        unsigned char* count = &counts[LIM];
        for (int v : nums) {
            int x = v + LIM, y = LIM - v + 64;
            if (count[v] < 3) ++count[v];
            has[x / 64] |= 1ull << x % 64;
            mirror[y / 64] |= 1ull << y % 64;
        }
        vector<Triplet> res;
        res.reserve(nums.size() * nums.size() / 6 + nums.size());
        if (count[0] == 3) res.push_back({0, 0, 0});
        for (int w = 0; w <= LIM / 64; ++w) {
            for (uint64_t m = has[w]; m; m &= m - 1) {
                int a = w * 64 + countr_zero(m) - LIM;
                if (a >= 0) break;
                if (count[a] > 1 && -2 * a <= LIM && count[-2 * a]) res.push_back({a, a, -2 * a});
                if (a % 2 == 0 && count[-a / 2] > 1) res.push_back({a, -a / 2, -a / 2});
                // a < b < c: b exists if bit x = b + LIM is set, c = -a - b if bit x + a + 64 of the mirror is set
                int low = max(a + 1, -LIM - a) + LIM, high = (-a - 1) / 2 + LIM;
                for (int i = low / 64; i <= high / 64; i += BLOCK) {
                    int from = i * 64 + a + 64, shift = from % 64;
                    const uint64_t *b = &has[i], *c = &mirror[from / 64];
                    array<uint64_t, BLOCK> hits;
                    uint64_t any = 0;
                    for (int k = 0; k < BLOCK; ++k) {
                        hits[k] = b[k] & (c[k] >> shift | c[k + 1] << 1 << (63 - shift));
                        any |= hits[k];
                    }
                    if (!any) continue;
                    for (int k = 0; k < BLOCK; ++k) {
                        for (uint64_t h = hits[k]; h; h &= h - 1) {
                            int x = (i + k) * 64 + countr_zero(h);
                            if (low <= x && x <= high) res.push_back({a, x - LIM, LIM - a - x});
                        }
                    }
                }
            }
        }
        for (int v : nums) count[v] = 0, has[(v + LIM) / 64] = 0, mirror[(LIM - v + 64) / 64] = 0;
        return res;
    }
};
