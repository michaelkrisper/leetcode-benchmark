// @algo Counts the letters of a word with SIMD in one register (26 counters of 8 bits) and looks the counts up in a flat hash table; the groups are stored one after the other in one array
// @out = $.ToLists()
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;
using System.Runtime.Intrinsics;

/// <summary>All groups one after the other and the end of each group.</summary>
public record Groups(string[] Strs, int[] Ends)
{
    public string[][] ToLists() => Ends.Select((end, i) => Strs[(i == 0 ? 0 : Ends[i - 1])..end]).ToArray();
}

public class Solution
{
    const int MaxN = 10000, Slots = 1 << 15;
    static readonly byte[] one = [.. new byte[31], 1, .. new byte[32]];
    static readonly ushort[] table = new ushort[Slots], group = new ushort[MaxN]; // table: number of the group + 1
    static readonly Vector256<byte>[] counts = new Vector256<byte>[MaxN]; // number of a, b, c, ...

    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    public Groups GroupAnagrams(string[] strs)
    {
        Span<int> starts = stackalloc int[strs.Length + 1];
        starts.Clear();
        Array.Clear(table);
        ref byte ones = ref MemoryMarshal.GetArrayDataReference(one);
        int size = 0;
        for (int i = 0; i < strs.Length; i++)
        {
            Vector256<byte> sum = default;
            foreach (char c in strs[i]) sum += Vector256.LoadUnsafe(ref ones, (nuint)(31 + 'a' - c & 31));
            var w = sum.AsUInt64() * Vector256.Create(0x9E3779B97F4A7C15, 0xC2B2AE3D27D4EB4F, 0x165667B19E3779F9, 0xD6E8FEB86659FD93);
            int slot = (int)(Vector256.Sum(w) >> 49);
            while (table[slot] != 0 && counts[table[slot] - 1] != sum) slot = (slot + 1) % Slots;
            if (table[slot] == 0)
            {
                counts[size] = sum;
                table[slot] = (ushort)++size;
            }
            group[i] = (ushort)(table[slot] - 1);
            starts[table[slot]]++;
        }
        for (int g = 0; g < size; g++) starts[g + 1] += starts[g];
        var res = new Groups(new string[strs.Length], starts.Slice(1, size).ToArray());
        for (int i = 0; i < strs.Length; i++) res.Strs[starts[group[i]]++] = strs[i];
        return res;
    }
}
