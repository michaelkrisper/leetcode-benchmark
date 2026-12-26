class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        int top = 0, bottom = matrix.size(), left = 0, right = matrix[0].size();
        vector<int> res;
        res.reserve(bottom * right);
        while (top < bottom && left < right) {
            for (int c = left; c < right; ++c) res.push_back(matrix[top][c]);
            ++top;
            --right;
            for (int r = top; r < bottom; ++r) res.push_back(matrix[r][right]);
            if (top < bottom) {
                --bottom;
                for (int c = right - 1; c >= left; --c) res.push_back(matrix[bottom][c]);
            }
            if (left < right) {
                for (int r = bottom - 1; r >= top; --r) res.push_back(matrix[r][left]);
                ++left;
            }
        }
        return res;
    }
};
