public class Solution
{
    public void Rotate(int[][] matrix)
    {
        // transpose, then mirror every row
        for (int i = 0; i < matrix.Length; i++)
        {
            for (int j = 0; j < i; j++)
            {
                (matrix[i][j], matrix[j][i]) = (matrix[j][i], matrix[i][j]);
            }
        }
        foreach (var row in matrix) Array.Reverse(row);
    }
}
