// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
#include <immintrin.h>

enum { MAXN = 300, WORDS = 5 };

typedef struct {
    uint64_t land[WORDS], first[WORDS];  // cells with land, leftmost cell of each strip
    int id[WORDS];                       // number of the last strip before this word
} Row;

static uint16_t parent[MAXN * MAXN / 2];

static int find(int x) {
    while (parent[x] != x) x = parent[x] = parent[parent[x]];
    return x;
}

static uint64_t starts(uint64_t bits, uint64_t* carry) {
    uint64_t res = bits & ~(bits << 1 | *carry);
    *carry = bits >> 63;
    return res;
}

int numIslands(char** grid, int gridSize, int* gridColSize) {
    Row rows[2] = {0};
    int strips = 0, joined = 0, n = gridColSize[0];
    for (int r = 0; r < gridSize; r++) {
        Row *row = &rows[r & 1], *above = &rows[~r & 1];
        char cells[64 * WORDS] = {0};
        uint64_t carry = 0, carryTouch = 0;
        memcpy(cells, grid[r], n);
        for (int w = 0; w < WORDS; w++) {
            __m256i a = _mm256_loadu_si256((void*)(cells + 64 * w)), b = _mm256_loadu_si256((void*)(cells + 64 * w + 32));
            uint64_t land = (uint32_t)_mm256_movemask_epi8(_mm256_slli_epi16(a, 7)) |  // lowest bit of '0' and '1'
                            (uint64_t)_mm256_movemask_epi8(_mm256_slli_epi16(b, 7)) << 32;
            row->land[w] = land;
            row->first[w] = starts(land, &carry);
            row->id[w] = strips - 1;
            for (int end = strips + __builtin_popcountll(row->first[w]); strips < end; strips++) parent[strips] = strips;
            for (uint64_t touch = starts(land & above->land[w], &carryTouch); touch; touch &= touch - 1) {
                uint64_t upTo = touch ^ (touch - 1);
                int x = find(row->id[w] + __builtin_popcountll(row->first[w] & upTo));
                int y = find(above->id[w] + __builtin_popcountll(above->first[w] & upTo));
                joined += x != y;
                parent[x > y ? x : y] = x < y ? x : y;
            }
        }
    }
    return strips - joined;
}
