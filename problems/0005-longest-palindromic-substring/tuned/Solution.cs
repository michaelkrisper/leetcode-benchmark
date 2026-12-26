// @algo Manacher: uses the symmetry of palindromes already found, linear instead of quadratic
public class Solution
{
    public string LongestPalindrome(string text)
    {
        ReadOnlySpan<char> s = text;
        int n = s.Length, start = 0, best = 0;
        Span<int> arm = stackalloc int[n]; // matching letters on each side of the center
        for (int even = 0; even < 2; even++)
        {
            int l = 0, r = -1; // palindrome that reaches furthest to the right
            for (int i = 0; i < n && 2 * (n - i) - 1 + even > best; i++)
            {
                int k = i > r ? 1 - even : Math.Min(arm[l + r - i + even], r - i + 1);
                while (i - k - even >= 0 && i + k < n && s[i - k - even] == s[i + k]) k++;
                arm[i] = k;
                if (i + k - 1 > r)
                {
                    l = i - k + 1 - even;
                    r = i + k - 1;
                    if (r - l + 1 > best)
                    {
                        best = r - l + 1;
                        start = l;
                    }
                }
            }
        }
        return text.Substring(start, best);
    }
}
