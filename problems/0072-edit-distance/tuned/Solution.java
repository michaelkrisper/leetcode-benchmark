// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 64 Zellen einer Spalte auf einmal
class Solution {
    public int minDistance(String word1, String word2) {
        int m = word1.length(), words = (m + 63) / 64, dist = m;
        if (m == 0) return word2.length();
        long[][] match = new long[26][words]; // positions of each letter in word1
        for (int i = 0; i < m; i++) match[word1.charAt(i) - 'a'][i / 64] |= 1L << i; // shifts use the low 6 bits only
        long[] up = new long[words], down = new long[words]; // cells one more or one less than the cell above
        Arrays.fill(up, -1);
        for (int j = 0; j < word2.length(); j++) dist += step(match[word2.charAt(j) - 'a'], up, down, m - 1);
        return dist;
    }

    /** Next column; returns the change of the last cell. */
    private static int step(long[] eq, long[] up, long[] down, int top) {
        long right = 0, left = 0, more = 1, less = 0; // cells one more or less than their left neighbor
        for (int w = 0; w < eq.length; w++) {
            long u = up[w], d = down[w], diag = eq[w] | d, e = eq[w] | less;
            long same = (((e & u) + u) ^ u) | e;
            right = d | ~(same | u);
            left = u & same;
            long r = right << 1 | more, l = left << 1 | less;
            more = right >>> 63;
            less = left >>> 63;
            up[w] = l | ~(diag | r);
            down[w] = r & diag;
        }
        return (int) (right >>> top & 1) - (int) (left >>> top & 1);
    }
}
