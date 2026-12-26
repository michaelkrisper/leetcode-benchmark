// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once; bytes instead of UTF-16
// @in s = Encoding.ASCII.GetBytes($)
// @out = Encoding.ASCII.GetString($)
public class Solution
{
    static int DecodedLength(ReadOnlySpan<byte> s)
    {
        Span<(int Start, int Times)> open = stackalloc (int, int)[16];
        int depth = 0, count = 0, len = 0;
        foreach (byte c in s)
        {
            if (c >= 'a')
            {
                len++;
            }
            else if (c <= '9')
            {
                count = 10 * count + (c - '0');
            }
            else if (c == '[')
            {
                open[depth++] = (len, count);
                count = 0;
            }
            else
            {
                var (start, times) = open[--depth];
                len = start + (len - start) * times;
            }
        }
        return len;
    }

    public byte[] DecodeString(ReadOnlySpan<byte> s)
    {
        byte[] result = GC.AllocateUninitializedArray<byte>(DecodedLength(s));
        Span<byte> output = result;
        Span<(int Start, int Times)> open = stackalloc (int, int)[16];
        int depth = 0, count = 0, end = 0;
        foreach (byte c in s)
        {
            if (c >= 'a')
            {
                output[end++] = c;
            }
            else if (c <= '9')
            {
                count = 10 * count + (c - '0');
            }
            else if (c == '[')
            {
                open[depth++] = (end, count);
                count = 0;
            }
            else
            {
                var (start, times) = open[--depth];
                int have = end - start;
                var all = output.Slice(start, have * times);
                for (int n; have < all.Length; have += n)
                {
                    n = Math.Min(have, all.Length - have);
                    all[..n].CopyTo(all[have..]);
                }
                end = start + all.Length;
            }
        }
        return result;
    }
}
