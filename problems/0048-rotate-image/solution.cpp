class Solution {
public:
    void rotate(vector<vector<int>>& matrix) {
        // transpose, then mirror every row
        for (size_t i = 0; i < matrix.size(); ++i) {
            for (size_t j = 0; j < i; ++j) swap(matrix[i][j], matrix[j][i]);
        }
        for (auto& row : matrix) reverse(row.begin(), row.end());
    }
};
