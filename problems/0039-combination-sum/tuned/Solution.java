// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @out byte[] = Solution.toLists($)
class Solution {
    private static final long[] REACH = new long[41]; // REACH[c]: bit s = s is a sum of candidates >= c
    private static final byte[] FOUND = new byte[24 * 150], PATH = new byte[24];

    /** 24 bytes per combination: size, then the values. */
    public byte[] combinationSum(int[] candidates, int target) {
        long set = 0, sums = 1;
        for (int c : candidates) set |= 1L << c;
        set &= (2L << target) - 1;
        for (int c = target; c > 1; c--) {
            if ((set >> c & 1) == 0) continue;
            for (int s = c; s <= target; s *= 2) sums |= sums << s;
            REACH[c] = sums;
        }
        return Arrays.copyOf(FOUND, extend(0, 1, set, target));
    }

    private static int extend(int end, int at, long candidates, int left) {
        for (; candidates != 0; candidates &= candidates - 1) {
            int c = Long.numberOfTrailingZeros(candidates);
            if ((REACH[c] >> left & 1) == 0) break;
            if ((REACH[c] >> left - c & 1) == 0) continue;
            PATH[at] = (byte) c;
            if (left == c) {
                PATH[0] = (byte) at;
                System.arraycopy(PATH, 0, FOUND, end, 24);
                end += 24;
            } else {
                end = extend(end, at + 1, candidates, left - c);
            }
        }
        return end;
    }

    static List<List<Integer>> toLists(byte[] combos) {
        var out = new ArrayList<List<Integer>>();
        for (int i = 0; i < combos.length; i += 24) {
            var list = new ArrayList<Integer>();
            for (int k = 1; k <= combos[i]; k++) list.add((int) combos[i + k]);
            out.add(list);
        }
        return out;
    }
}
