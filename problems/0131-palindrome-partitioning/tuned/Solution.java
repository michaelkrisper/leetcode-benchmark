// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out Solution.Partitions = $.toLists()
class Solution {
    /** Lengths of the pieces, one byte each: two long per partition. */
    record Partitions(String s, long[] rows) {
        List<List<String>> toLists() {
            var out = new ArrayList<List<String>>();
            for (int i = 0; i < rows.length; i += 2) {
                var pieces = new ArrayList<String>();
                for (int at = 0, k = 0; at < s.length(); k++) {
                    int len = (int) (rows[i + k / 8] >> 8 * (k % 8)) & 255;
                    pieces.add(s.substring(at, at + len));
                    at += len;
                }
                out.add(pieces);
            }
            return out;
        }
    }

    private static final long[] ROWS = new long[2 << 15]; // partitions of all suffixes except the whole string

    public Partitions partition(String s) {
        int n = s.length(), total = 2;
        int[] first = new int[17], count = new int[17], ends = new int[17]; // ends[i] bit e: s[i..e) is a palindrome
        for (int center = 0; center < 2 * n; center++) {
            for (int l = center / 2, r = (center + 1) / 2; l >= 0 && r < n && s.charAt(l) == s.charAt(r); l--, r++) ends[l] |= 2 << r;
        }
        count[n] = 2;
        long[] res = null;
        for (int i = n - 1; i >= 0; i--) {
            for (int m = ends[i]; m != 0; m &= m - 1) count[i] += count[Integer.numberOfTrailingZeros(m)];
            if (i == 0) res = new long[count[0]];
            long[] to = i == 0 ? res : ROWS;
            int at = i == 0 ? 0 : total;
            first[i] = total;
            total += count[i];
            for (int m = ends[i]; m != 0; m &= m - 1) {
                int e = Integer.numberOfTrailingZeros(m);
                prepend(e - i, ROWS, first[e], count[e], to, at);
                at += count[e];
            }
        }
        return new Partitions(s, res);
    }

    private static void prepend(int piece, long[] rows, int from, int n, long[] to, int at) {
        for (int k = 0; k < n; k += 2) {
            long low = rows[from + k], high = rows[from + k + 1];
            to[at + k] = low << 8 | piece;
            to[at + k + 1] = high << 8 | low >>> 56;
        }
    }
}
