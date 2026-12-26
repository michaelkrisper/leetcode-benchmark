// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
using System.Numerics;

public class MedianFinder
{
    const int Lim = 100000, Size = 2 * Lim + 1;
    readonly ushort[] count = new ushort[Size]; // of each number + Lim
    readonly ulong[] exists = new ulong[Size / 64 + 1];
    int n, low, below; // low: lower median, below: how many numbers are smaller

    int Next(int x)
    {
        int w = ++x >> 6;
        ulong bits = exists[w] & ~0UL << x;
        while (bits == 0) bits = exists[++w];
        return w * 64 + BitOperations.TrailingZeroCount(bits);
    }

    int Previous(int x)
    {
        int w = x >> 6;
        ulong bits = exists[w] & (1UL << x) - 1;
        while (bits == 0) bits = exists[--w];
        return w * 64 + BitOperations.Log2(bits);
    }

    public void AddNum(int num)
    {
        int x = num + Lim;
        count[x]++;
        exists[x >> 6] |= 1UL << x;
        if (n++ == 0)
        {
            low = x;
            return;
        }
        if (x < low) below++;
        int middle = n - 1 >> 1;
        if (below > middle)
        {
            low = Previous(low);
            below -= count[low];
        }
        else if (below + count[low] <= middle)
        {
            below += count[low];
            low = Next(low);
        }
    }

    public double FindMedian()
    {
        int high = (n & 1) == 0 && below + count[low] <= n >> 1 ? Next(low) : low;
        return (low + high) / 2.0 - Lim;
    }
}
