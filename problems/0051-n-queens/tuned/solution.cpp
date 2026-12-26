// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out = toLists($)
struct Boards {
    string text;  // all boards one after the other, n rows of n characters each
    int n;
};

vector<vector<string>> toLists(const Boards& b) {
    vector<vector<string>> out(b.text.size() / (b.n * b.n));
    for (size_t i = 0; i < b.text.size(); i += b.n) out[i / (b.n * b.n)].push_back(b.text.substr(i, b.n));
    return out;
}

class Solution {
    array<uint64_t, 352> found;  // 4 bits per row: column of the queen
    int count;

    void place(int n, int row, unsigned cols, unsigned left, unsigned right, uint64_t board) {
        if (row == n) {
            found[count++] = board;
            return;
        }
        for (unsigned free = ((1u << n) - 1) & ~(cols | left | right); free; free &= free - 1) {
            unsigned bit = free & -free;
            place(n, row + 1, cols | bit, (left | bit) << 1, (right | bit) >> 1, board | (uint64_t)countr_zero(bit) << 4 * row);
        }
    }

public:
    Boards solveNQueens(int n) {
        count = 0;
        for (int c = 0; c < n / 2; ++c) place(n, 1, 1 << c, 2 << c, 1 << c >> 1, c);
        int mirrored = count;
        if (n % 2) place(n, 1, 1 << n / 2, 2 << n / 2, 1 << n / 2 >> 1, n / 2);
        Boards res{string((count + mirrored) * n * n, '.'), n};
        char* text = res.text.data();
        for (int i = 0; i < count + mirrored; ++i) {
            uint64_t board = found[i < count ? i : i - count];
            for (int r = 0; r < n; ++r, board >>= 4, text += n) text[i < count ? board & 15 : n - 1 - (board & 15)] = 'Q';
        }
        return res;
    }
};
