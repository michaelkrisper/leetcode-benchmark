// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out = $.ToStrings()
using System.Runtime.InteropServices;
using System.Runtime.Intrinsics.X86;

/// <summary>16 characters each, the first Len count.</summary>
public record Words((ulong, ulong)[] Items, int Len)
{
    public string[] ToStrings() => Items.Select(w => System.Text.Encoding.ASCII.GetString(MemoryMarshal.AsBytes([w.Item1, w.Item2])[..Len])).ToArray();
}

public class Solution
{
    const int MaxWords = 1430;
    static readonly ushort[][] words = [.. Enumerable.Range(0, 20).Select(_ => new ushort[MaxWords])]; // 10 * (length % 2) + open brackets, bit i: bracket i opens

    public Words GenerateParenthesis(int n)
    {
        Span<int> size = stackalloc int[20];
        size.Clear();
        size[0] = 1;
        words[0][0] = 0;
        for (int p = 0; p < 2 * n; p++)
        {
            int now = 10 * (p % 2), next = 10 - now;
            for (int b = 0; b <= n; b++)
            {
                bool possible = b < 2 * n - p;
                int opened = possible && b > 0 ? size[now + b - 1] : 0, closed = possible ? size[now + b + 1] : 0;
                var to = words[next + b].AsSpan();
                if (opened > 0) Open(words[now + b - 1].AsSpan(0, opened), 1 << p, to);
                words[now + b + 1].AsSpan(0, closed).CopyTo(to[opened..]);
                size[next + b] = opened + closed;
            }
        }
        var res = new (ulong, ulong)[size[0]];
        for (int i = 0; i < res.Length; i++) res[i] = (Brackets(words[0][i]), Brackets((uint)words[0][i] >> 8));
        return new(res, 2 * n);
    }

    static void Open(ReadOnlySpan<ushort> from, int bracket, Span<ushort> to)
    {
        to = to[..from.Length];
        for (int i = 0; i < from.Length; i++) to[i] = (ushort)(from[i] | bracket);
    }

    /// <summary>A bracket for each of 8 bits, set = opening; ')' is '(' + 1.</summary>
    static ulong Brackets(uint bits) => 0x2929292929292929 - Bmi2.X64.ParallelBitDeposit(bits, 0x0101010101010101);
}
