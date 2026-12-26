// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out = toLists($)
using Row = unsigned __int128;  // lengths of the pieces, one byte each

struct Partitions {
    vector<Row> rows;
    string_view s;
};

vector<vector<string>> toLists(const Partitions& p) {
    vector<vector<string>> out;
    for (const Row& row : p.rows) {
        auto len = (const unsigned char*)&row;
        out.emplace_back();
        for (size_t at = 0; at < p.s.size(); at += *len++) out.back().emplace_back(p.s.substr(at, *len));
    }
    return out;
}

class Solution {
    array<Row, 1 << 15> rows;  // partitions of all suffixes except the whole string

public:
    Partitions partition(string_view s) {
        int n = s.size(), total = 1;
        array<int, 17> first, count;
        array<unsigned, 17> ends{};  // ends[i] bit e: s[i..e) is a palindrome
        for (int center = 0; center < 2 * n; ++center) {
            for (int l = center / 2, r = (center + 1) / 2; l >= 0 && r < n && s[l] == s[r]; --l, ++r) ends[l] |= 2u << r;
        }
        rows[0] = 0;
        first[n] = 0;
        count[n] = 1;
        Partitions res{{}, s};
        for (int i = n - 1; i >= 0; --i) {
            count[i] = 0;
            for (unsigned m = ends[i]; m; m &= m - 1) count[i] += count[countr_zero(m)];
            if (i == 0) res.rows.resize(count[0]);
            Row* to = i == 0 ? res.rows.data() : &rows[total];
            first[i] = total;
            total += count[i];
            for (unsigned m = ends[i]; m; m &= m - 1) {
                int e = countr_zero(m);
                const Row* from = &rows[first[e]];
                for (int k = 0; k < count[e]; ++k) *to++ = from[k] << 8 | (e - i);
            }
        }
        return res;
    }
};
