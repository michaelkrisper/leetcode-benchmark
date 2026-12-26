// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 64 Zellen einer Spalte auf einmal
class Solution {
    static constexpr int WORDS = 8;  // 500 letters
    using Column = array<uint64_t, WORDS>;

public:
    int minDistance(string_view word1, string_view word2) {
        int m = word1.size(), words = (m + 63) / 64, top = (m - 1) & 63, dist = m;
        if (m == 0) return word2.size();
        array<Column, 26> match{};  // positions of each letter in word1
        Column up, down{};          // cells one more or one less than the cell above
        up.fill(-1);
        for (int i = 0; i < m; ++i) match[word1[i] - 'a'][i / 64] |= 1ull << (i & 63);
        for (char c : word2) {
            const Column& eq = match[c - 'a'];
            uint64_t right = 0, left = 0, more = 1, less = 0;  // cells one more or less than their left neighbor
            for (int w = 0; w < words; ++w) {
                uint64_t diag = eq[w] | down[w], e = eq[w] | less;
                uint64_t same = (((e & up[w]) + up[w]) ^ up[w]) | e;
                right = down[w] | ~(same | up[w]);
                left = up[w] & same;
                uint64_t r = right << 1 | more, l = left << 1 | less;
                more = right >> 63;
                less = left >> 63;
                up[w] = l | ~(diag | r);
                down[w] = r & diag;
            }
            dist += (int)(right >> top & 1) - (int)(left >> top & 1);
        }
        return dist;
    }
};
