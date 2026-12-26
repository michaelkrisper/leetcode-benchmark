class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        int top = 0, bottom = matrix.length, left = 0, right = matrix[0].length;
        var res = new ArrayList<Integer>(bottom * right);
        while (top < bottom && left < right) {
            for (int c = left; c < right; c++) res.add(matrix[top][c]);
            top++;
            right--;
            for (int r = top; r < bottom; r++) res.add(matrix[r][right]);
            if (top < bottom) {
                bottom--;
                for (int c = right - 1; c >= left; c--) res.add(matrix[bottom][c]);
            }
            if (left < right) {
                for (int r = bottom - 1; r >= top; r--) res.add(matrix[r][left]);
                left++;
            }
        }
        return res;
    }
}
