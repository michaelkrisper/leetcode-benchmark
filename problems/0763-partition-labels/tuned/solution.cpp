// @algo First and last position of each letter in one pass without jumps, then only the at most 26 letters are merged instead of looking at every character again
class Solution {
public:
    vector<int> partitionLabels(string_view s) {
        array<int, 32> first{}, last;  // first: position + 1, 0 = no such letter
        array<uint64_t, 8> starts{};   // bit i: a letter occurs for the first time at i
        int n = s.size(), from = 0, end = 0;
        for (int i = 0, j = n - 1; j >= 0; ++i, --j) {
            last[s[i] & 31] = i;
            first[s[j] & 31] = j + 1;
        }
        for (int f : first) {
            if (f) starts[(f - 1) / 64] |= 1ull << (f - 1) % 64;
        }
        vector<int> res;
        res.reserve(26);
        for (int w = 0; w < 8; ++w) {
            for (uint64_t m = starts[w]; m; m &= m - 1) {
                int i = w * 64 + countr_zero(m);
                if (i > end) res.push_back(i - exchange(from, i));
                end = max(end, last[s[i] & 31]);
            }
        }
        res.push_back(n - from);
        return res;
    }
};
