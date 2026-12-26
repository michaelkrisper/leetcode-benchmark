public class Solution
{
    public bool SearchMatrix(int[][] matrix, int target)
    {
        int n = matrix[0].Length;
        int lo = 0, hi = matrix.Length * n;
        while (lo < hi)
        {
            int mid = lo + (hi - lo) / 2;
            int x = matrix[mid / n][mid % n];
            if (x == target) return true;
            if (x < target) lo = mid + 1;
            else hi = mid;
        }
        return false;
    }
}
