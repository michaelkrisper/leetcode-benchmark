// @algo Values as a bit set: for each a the mirrored set is shifted and combined with the original, so one step checks 64 (256 with SIMD) values of b at once; triplets one after the other in one array
// @out int[] = Solution.toLists($)
class Solution {
    private static final int LIM = 100000, WORDS = 2 * LIM / 64 + 4;
    private static final byte[] COUNTS = new byte[2 * LIM + 1]; // of each value, at most 3
    private static final long[] HAS = new long[WORDS], MIRROR = new long[WORDS]; // bit v + LIM and bit LIM - v + 64: value v exists
    private static final long[] HITS = new long[WORDS];
    private static int[] found = new int[3 << 12];
    private static int end;

    /** Three numbers per triplet. */
    public int[] threeSum(int[] nums) {
        for (int v : nums) {
            int x = v + LIM, y = LIM - v + 64;
            if (COUNTS[x] < 3) COUNTS[x]++;
            HAS[x / 64] |= 1L << x;
            MIRROR[y / 64] |= 1L << y;
        }
        end = 0;
        if (COUNTS[LIM] == 3) add(0, 0, 0);
        for (int w = 0; w <= LIM / 64; w++) {
            for (long m = HAS[w]; m != 0; m &= m - 1) {
                int a = w * 64 + Long.numberOfTrailingZeros(m) - LIM;
                if (a >= 0) break;
                if (COUNTS[a + LIM] > 1 && -2 * a <= LIM && COUNTS[LIM - 2 * a] > 0) add(a, a, -2 * a);
                if (a % 2 == 0 && COUNTS[LIM - a / 2] > 1) add(a, -a / 2, -a / 2);
                collect(a);
            }
        }
        for (int v : nums) COUNTS[v + LIM] = 0;
        Arrays.fill(HAS, 0);
        Arrays.fill(MIRROR, 0);
        return Arrays.copyOf(found, end);
    }

    /** a < b < c: b exists if bit x = b + LIM is set, c = -a - b if bit x + a + 64 of the mirror is set. */
    private static void collect(int a) {
        int low = Math.max(a + 1, -LIM - a) + LIM, high = (-a - 1) / 2 + LIM;
        int first = low / 64, from = first * 64 + a + 64, n = high / 64 - first + 1;
        match(HAS, first, MIRROR, from / 64, from % 64, HITS, n);
        for (int i = 0; i < n; i++) {
            for (long h = HITS[i]; h != 0; h &= h - 1) {
                int x = (first + i) * 64 + Long.numberOfTrailingZeros(h);
                if (low <= x && x <= high) add(a, x - LIM, LIM - a - x);
            }
        }
    }

    private static void match(long[] b, int i, long[] c, int j, int shift, long[] hits, int n) {
        int rest = 63 - shift;
        for (int k = 0; k < n; k++) hits[k] = b[i + k] & (c[j + k] >>> shift | c[j + k + 1] << 1 << rest);
    }

    private static void add(int a, int b, int c) {
        if (end == found.length) found = Arrays.copyOf(found, 2 * end);
        found[end] = a;
        found[end + 1] = b;
        found[end + 2] = c;
        end += 3;
    }

    static List<List<Integer>> toLists(int[] triplets) {
        var out = new ArrayList<List<Integer>>();
        for (int i = 0; i < triplets.length; i += 3) out.add(List.of(triplets[i], triplets[i + 1], triplets[i + 2]));
        return out;
    }
}
