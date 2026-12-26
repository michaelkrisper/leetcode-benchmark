// @algo Bit-parallel: one machine word computes 64 cells of a row at once with one addition including the carry
class Solution {
    static constexpr int WORDS = 16;  // 1000 letters
    using Row = array<uint64_t, WORDS>;

public:
    int longestCommonSubsequence(string_view text1, string_view text2) {
        array<Row, 26> match{};  // positions of each letter in text1
        Row row;                 // bit i is 0 if the result grows with letter i of text1
        row.fill(-1);
        int words = (text1.size() + 63) / 64;
        for (size_t i = 0; i < text1.size(); ++i) match[text1[i] - 'a'][i / 64] |= 1ull << (i & 63);
        for (char c : text2) {
            const Row& eq = match[c - 'a'];
            unsigned long long carry = 0;
            for (int w = 0; w < words; ++w) {
                uint64_t sum = __builtin_addcll(row[w], row[w] & eq[w], carry, &carry);
                row[w] = sum | (row[w] & ~eq[w]);
            }
        }
        return accumulate(row.begin(), row.begin() + words, 0, [](int n, uint64_t w) { return n + popcount(~w); });
    }
};
