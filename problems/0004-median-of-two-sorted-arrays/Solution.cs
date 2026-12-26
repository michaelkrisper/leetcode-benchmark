public class Solution
{
    public double FindMedianSortedArrays(int[] nums1, int[] nums2)
    {
        if (nums1.Length > nums2.Length) return FindMedianSortedArrays(nums2, nums1);
        int m = nums1.Length, n = nums2.Length;
        int half = (m + n + 1) / 2;
        int lo = 0, hi = m;
        // i elements from nums1 and j = half - i from nums2 form the left half
        while (lo <= hi)
        {
            int i = (lo + hi) / 2;
            int j = half - i;
            int l1 = i > 0 ? nums1[i - 1] : int.MinValue;
            int r1 = i < m ? nums1[i] : int.MaxValue;
            int l2 = j > 0 ? nums2[j - 1] : int.MinValue;
            int r2 = j < n ? nums2[j] : int.MaxValue;
            if (l1 > r2)
            {
                hi = i - 1;
            }
            else if (l2 > r1)
            {
                lo = i + 1;
            }
            else
            {
                int left = Math.Max(l1, l2);
                if ((m + n) % 2 == 1) return left;
                return ((double)left + Math.Min(r1, r2)) / 2.0;
            }
        }
        return 0.0;
    }
}
