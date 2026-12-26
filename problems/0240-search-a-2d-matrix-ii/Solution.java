class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        // from the top right corner: left is smaller, down is larger
        int r = 0, c = matrix[0].length - 1;
        while (r < matrix.length && c >= 0) {
            int x = matrix[r][c];
            if (x == target) return true;
            if (x > target) c--;
            else r++;
        }
        return false;
    }
}
