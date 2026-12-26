// @algo Board as a bit mask in one register: neighbours, matching letters and unvisited cells with a few bit operations (no check of the letter frequencies in advance, it would defeat the benchmark)
class Solution {
    array<uint64_t, 15> at;  // cells of each letter of the word, 8 bits per row
    int last;

    // next: cells where letter i can be
    bool walk(int i, uint64_t next, uint64_t free) const {
        if (i == last) return next;
        for (; next; next &= next - 1) {
            uint64_t cell = next & -next, rest = free ^ cell;
            uint64_t near = (cell << 1 | cell >> 1 | cell << 8 | cell >> 8) & rest & at[i + 1];
            if (near && walk(i + 1, near, rest)) return true;
        }
        return false;
    }

public:
    bool exist(const vector<vector<char>>& board, string_view word) {
        array<uint64_t, 'z' + 1> cells{};
        for (size_t r = 0; r < board.size(); ++r) {
            for (size_t c = 0; c < board[r].size(); ++c) cells[board[r][c]] |= 1ull << (8 * r + c);
        }
        ranges::transform(word, at.begin(), [&](char c) { return cells[c]; });
        last = word.size() - 1;
        return walk(0, at[0], ~0ull);
    }
};
