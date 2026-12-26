// @algo Digits as bytes: one 64-bit addition adds 8 digits, adding 246 per byte makes the carry ripple by itself; one memory block instead of a node per digit
// @in l1 = Digits.From($)
// @in l2 = Digits.From($)
// @out = $.ToList()
/// <summary>8 digits per word, one per byte, lowest first, then zeros.</summary>
public record Digits(ulong[] Words, int Size)
{
    public static Digits From(ListNode head)
    {
        int[] vals = Lc.Values(head);
        var words = new ulong[13];
        for (int i = 0; i < vals.Length; i++) words[i / 8] |= (ulong)vals[i] << i % 8 * 8;
        return new(words, vals.Length);
    }

    public ListNode ToList() => Lc.List(Enumerable.Range(0, Size).Select(i => (int)(Words[i / 8] >> i % 8 * 8 & 255)).ToArray());
}

public class Solution
{
    public Digits AddTwoNumbers(Digits l1, Digits l2)
    {
        const ulong Each = 0x0101010101010101;
        ulong[] a = l1.Words, b = l2.Words, sum = new ulong[13];
        ulong carry = 0;
        for (int i = 0; i < sum.Length && i < a.Length && i < b.Length; i++)
        {
            ulong s = a[i] + b[i] + carry + 246 * Each; // a byte overflows if its sum is at least 10
            carry = s < 246 * Each ? 1UL : 0;
            sum[i] = s - (s >> 7 & Each) * 246; // the others are 246 too large
        }
        int size = Math.Max(l1.Size, l2.Size);
        return new(sum, size + (int)(sum[size / 8] >> size % 8 * 8 & 1));
    }
}
