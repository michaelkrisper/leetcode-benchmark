// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
class MedianFinder {
    private static final int LIM = 100000, SIZE = 2 * LIM + 1;
    private final char[] count = new char[SIZE]; // of each number + LIM
    private final long[] exists = new long[SIZE / 64 + 1];
    private int n, low, below; // low: lower median, below: how many numbers are smaller

    private int next(int x) {
        int w = ++x >> 6;
        long bits = exists[w] & -1L << x;
        while (bits == 0) bits = exists[++w];
        return w * 64 + Long.numberOfTrailingZeros(bits);
    }

    private int previous(int x) {
        int w = x >> 6;
        long bits = exists[w] & (1L << x) - 1;
        while (bits == 0) bits = exists[--w];
        return w * 64 + 63 - Long.numberOfLeadingZeros(bits);
    }

    public void addNum(int num) {
        int x = num + LIM;
        count[x]++;
        exists[x >> 6] |= 1L << x;
        if (n++ == 0) {
            low = x;
            return;
        }
        if (x < low) below++;
        int middle = n - 1 >> 1;
        if (below > middle) {
            low = previous(low);
            below -= count[low];
        } else if (below + count[low] <= middle) {
            below += count[low];
            low = next(low);
        }
    }

    public double findMedian() {
        int high = (n & 1) == 0 && below + count[low] <= n >> 1 ? next(low) : low;
        return (low + high) / 2.0 - LIM;
    }
}
