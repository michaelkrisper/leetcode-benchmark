// @algo All rows in one single array instead of 30 separate ones
// @out = toRows($)
struct Triangle {
    unique_ptr<int[]> cells;  // row i starts at i * (i + 1) / 2
    int rows;
};

vector<vector<int>> toRows(const Triangle& t) {
    vector<vector<int>> out;
    const int* row = t.cells.get();
    for (int i = 1; i <= t.rows; row += i++) out.emplace_back(row, row + i);
    return out;
}

class Solution {
public:
    Triangle generate(int numRows) {
        Triangle res{make_unique_for_overwrite<int[]>(numRows * (numRows + 1) / 2), numRows};
        const int* above = res.cells.get();
        for (int i = 0; i < numRows; ++i) {
            int* __restrict row = const_cast<int*>(above) + i;
            row[0] = row[i] = 1;
            for (int j = 1; j < i; ++j) row[j] = above[j - 1] + above[j];
            above = row;
        }
        return res;
    }
};
