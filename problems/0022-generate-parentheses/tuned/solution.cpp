// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out = toStrings($)
#include <immintrin.h>

struct Words {
    vector<array<char, 16>> words;  // the first len characters count
    int len;
};

vector<string> toStrings(const Words& w) {
    vector<string> out;
    for (const auto& x : w.words) out.emplace_back(x.data(), w.len);
    return out;
}

class Solution {
    static constexpr int MAXWORDS = 1430;
    array<array<array<uint16_t, MAXWORDS>, 10>, 2> words;  // [length % 2][open brackets], bit i: bracket i opens

public:
    Words generateParenthesis(int n) {
        array<array<int, 10>, 2> size{{{1}}};
        words[0][0][0] = 0;
        for (int p = 0; p < 2 * n; ++p) {
            auto &from = words[p % 2], &to = words[1 - p % 2];
            auto &had = size[p % 2], &has = size[1 - p % 2];
            for (int b = 0; b <= n; ++b) {
                bool possible = b < 2 * n - p;
                int opened = possible && b > 0 ? had[b - 1] : 0, closed = possible ? had[b + 1] : 0;
                if (b > 0) transform(from[b - 1].begin(), from[b - 1].begin() + opened, to[b].begin(), [=](uint16_t w) { return w | 1 << p; });
                copy_n(from[b + 1].begin(), closed, to[b].begin() + opened);
                has[b] = opened + closed;
            }
        }
        Words res{{}, 2 * n};
        res.words.resize(size[0][0]);
        for (size_t i = 0; i < res.words.size(); ++i) {
            array<uint64_t, 2> text;
            for (int k = 0; k < 2; ++k) {  // ')' is '(' + 1
                text[k] = 0x2929292929292929 - _pdep_u64(words[0][0][i] >> 8 * k, 0x0101010101010101);
            }
            res.words[i] = bit_cast<array<char, 16>>(text);
        }
        return res;
    }
};
