class Solution {
    public void rotate(int[][] matrix) {
        // transpose, then mirror every row
        for (int i = 0; i < matrix.length; i++) {
            for (int j = 0; j < i; j++) {
                int x = matrix[i][j];
                matrix[i][j] = matrix[j][i];
                matrix[j][i] = x;
            }
        }
        for (var row : matrix) {
            for (int lo = 0, hi = row.length - 1; lo < hi; lo++, hi--) {
                int x = row[lo];
                row[lo] = row[hi];
                row[hi] = x;
            }
        }
    }
}
