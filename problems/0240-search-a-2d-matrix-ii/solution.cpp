class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        // from the top right corner: left is smaller, down is larger
        int r = 0, c = (int)matrix[0].size() - 1;
        while (r < (int)matrix.size() && c >= 0) {
            int x = matrix[r][c];
            if (x == target) return true;
            if (x > target) --c;
            else ++r;
        }
        return false;
    }
};
