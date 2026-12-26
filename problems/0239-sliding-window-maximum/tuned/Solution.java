// @algo Doubles the window width in each pass (maximum of two half windows); the loop is so simple that the JIT turns it into SIMD
// @in nums short[] = Solution.toShorts($)
// @out short[] = Solution.toInts($)
class Solution {
    public short[] maxSlidingWindow(short[] nums, int k) {
        int n = nums.length;
        short[] best = nums, next = new short[n], spare = new short[n]; // best: maximum of the next width numbers
        for (int width = 1, step; width < k; width += step) {
            step = Math.min(width, k - width);
            n -= step;
            widen(best, next, step, n);
            short[] unused = best == nums ? spare : best;
            best = next;
            next = unused;
        }
        return Arrays.copyOf(best, n);
    }

    private static void widen(short[] from, short[] to, int step, int n) {
        for (int i = 0; i < n; i++) to[i] = (short) Math.max(from[i], from[i + step]);
    }

    static short[] toShorts(int[] a) {
        var out = new short[a.length];
        for (int i = 0; i < a.length; i++) out[i] = (short) a[i];
        return out;
    }

    static int[] toInts(short[] a) {
        var out = new int[a.length];
        for (int i = 0; i < a.length; i++) out[i] = a[i];
        return out;
    }
}
