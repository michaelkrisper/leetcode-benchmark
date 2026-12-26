// @algo Counts the letters of a word with SIMD in one register (26 counters of 8 bits) and looks the counts up in a flat hash table; the groups are stored one after the other in one array
// @out = toLists($)
struct Groups {
    vector<string_view> strs;  // all groups one after the other
    vector<int> ends;          // end of each group
};

vector<vector<string>> toLists(const Groups& g) {
    vector<vector<string>> out;
    for (int start = 0; int end : g.ends) out.emplace_back(g.strs.begin() + exchange(start, end), g.strs.begin() + end);
    return out;
}

class Solution {
    static constexpr int MAXN = 10000, SLOTS = 1 << 15;
    using Counts [[gnu::vector_size(32)]] = unsigned char;  // number of a, b, c, ...

    array<uint16_t, SLOTS> table{};  // number of the group + 1
    array<uint16_t, MAXN> group;
    array<Counts, MAXN> counts;

    static unsigned slotOf(Counts c) {
        auto w = bit_cast<array<uint64_t, 4>>(c);
        return (w[0] * 0x9E3779B97F4A7C15 + w[1] * 0xC2B2AE3D27D4EB4F + w[2] * 0x165667B19E3779F9 + w[3] * 0xD6E8FEB86659FD93) >> 49;
    }

public:
    Groups groupAnagrams(span<const string> strs) {
        alignas(64) static constexpr array<unsigned char, 64> ONE = [] {
            array<unsigned char, 64> a{};
            a[31] = 1;
            return a;
        }();
        int size = 0;
        vector<int> starts(strs.size() + 1);
        for (size_t i = 0; i < strs.size(); ++i) {
            Counts sum{};
            for (char c : strs[i]) {
                Counts one;
                memcpy(&one, &ONE[31 + 'a' - c], sizeof one);
                sum += one;
            }
            unsigned slot = slotOf(sum);
            while (table[slot] && memcmp(&counts[table[slot] - 1], &sum, sizeof sum)) slot = (slot + 1) % SLOTS;
            if (!table[slot]) {
                counts[size] = sum;
                table[slot] = ++size;
            }
            group[i] = table[slot] - 1;
            ++starts[group[i] + 1];
        }
        partial_sum(starts.begin(), starts.begin() + size + 1, starts.begin());
        Groups res{vector<string_view>(strs.size()), vector<int>(starts.begin() + 1, starts.begin() + size + 1)};
        for (size_t i = 0; i < strs.size(); ++i) res.strs[starts[group[i]]++] = strs[i];
        return res;
    }
};
