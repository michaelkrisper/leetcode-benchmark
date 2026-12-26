// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers
public class Solution
{
    const int Limit = 100000, Digit = 512;
    static readonly uint[] vals = new uint[50000], sorted = new uint[50000]; // kept between calls

    public ListNode SortList(ListNode head)
    {
        Span<int> low = stackalloc int[Digit], high = stackalloc int[Digit];
        int n = 0;
        for (var node = head; node != null; node = node.next)
        {
            uint x = vals[n++] = (uint)(node.val + Limit); // below 2^18
            low[(int)(x % Digit)]++;
            high[(int)(x / Digit)]++;
        }
        int a = 0, b = 0;
        for (int v = 0; v < Digit; v++)
        {
            (low[v], a) = (a, a + low[v]);
            (high[v], b) = (b, b + high[v]);
        }
        foreach (uint x in vals.AsSpan(0, n)) sorted[low[(int)(x % Digit)]++] = x;
        foreach (uint x in sorted.AsSpan(0, n)) vals[high[(int)(x / Digit)]++] = x;
        n = 0;
        for (var node = head; node != null; node = node.next) node.val = (int)vals[n++] - Limit;
        return head;
    }
}
