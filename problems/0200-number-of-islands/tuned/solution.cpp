// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
#include <immintrin.h>

class Solution {
    static constexpr int MAXN = 300, WORDS = 5;

    struct Row {
        array<uint64_t, WORDS> land, first;  // cells with land, leftmost cell of each strip
        array<int, WORDS> id;                // number of the last strip before this word
    };

    array<uint16_t, MAXN * MAXN / 2> parent;

    int find(int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }

    static uint64_t starts(uint64_t bits, uint64_t& carry) { return bits & ~(bits << 1 | exchange(carry, bits >> 63)); }

public:
    int numIslands(const vector<vector<char>>& grid) {
        Row row, above{};
        int strips = 0, joined = 0;
        for (auto& line : grid) {
            array<char, 64 * WORDS> cells{};
            uint64_t carry = 0, carryTouch = 0;
            memcpy(cells.data(), line.data(), line.size());
            for (int w = 0; w < WORDS; ++w) {
                auto half = [&](int i) {  // lowest bit of '0' and '1'
                    return (uint32_t)_mm256_movemask_epi8(_mm256_slli_epi16(_mm256_loadu_si256((const __m256i*)&cells[i]), 7));
                };
                uint64_t land = half(64 * w) | (uint64_t)half(64 * w + 32) << 32;
                row.land[w] = land;
                row.first[w] = starts(land, carry);
                row.id[w] = strips - 1;
                for (int end = strips + popcount(row.first[w]); strips < end; ++strips) parent[strips] = strips;
                for (uint64_t touch = starts(land & above.land[w], carryTouch); touch; touch &= touch - 1) {
                    uint64_t upTo = touch ^ (touch - 1);
                    int x = find(row.id[w] + popcount(row.first[w] & upTo));
                    int y = find(above.id[w] + popcount(above.first[w] & upTo));
                    joined += x != y;
                    parent[max(x, y)] = min(x, y);
                }
            }
            swap(row, above);
        }
        return strips - joined;
    }
};
