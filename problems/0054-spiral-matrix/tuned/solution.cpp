// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix = toMatrix($)
struct Matrix {
    vector<int> cells;
    int rows, cols;
};

Matrix toMatrix(const vector<vector<int>>& rows) {
    Matrix m{{}, (int)rows.size(), (int)rows[0].size()};
    for (auto& r : rows) m.cells.insert(m.cells.end(), r.begin(), r.end());
    return m;
}

class Solution {
public:
    vector<int> spiralOrder(const Matrix& m) {
        vector<int> res(m.cells.size());
        int* out = res.data();
        const int* cell = m.cells.data() - 1;
        int length[] = {m.cols, m.rows - 1}, step[] = {1, m.cols, -1, -m.cols};
        for (int turn = 0; length[turn & 1] > 0; ++turn) {
            for (int k = length[turn & 1]--, d = step[turn & 3]; k > 0; --k) *out++ = *(cell += d);
        }
        return res;
    }
};
