public class Solution
{
    public IList<int> SpiralOrder(int[][] matrix)
    {
        int top = 0, bottom = matrix.Length, left = 0, right = matrix[0].Length;
        var res = new List<int>(bottom * right);
        while (top < bottom && left < right)
        {
            for (int c = left; c < right; c++) res.Add(matrix[top][c]);
            top++;
            right--;
            for (int r = top; r < bottom; r++) res.Add(matrix[r][right]);
            if (top < bottom)
            {
                bottom--;
                for (int c = right - 1; c >= left; c--) res.Add(matrix[bottom][c]);
            }
            if (left < right)
            {
                for (int r = bottom - 1; r >= top; r--) res.Add(matrix[r][left]);
                left++;
            }
        }
        return res;
    }
}
