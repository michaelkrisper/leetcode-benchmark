// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out Solution.Words = $.toStrings()
class Solution {
    /** Two long with 8 characters each per word, the first len count. */
    record Words(long[] text, int len) {
        List<String> toStrings() {
            var out = new ArrayList<String>();
            for (int i = 0; i < text.length; i += 2) {
                var s = new StringBuilder();
                for (int k = 0; k < len; k++) s.append((char) (text[i + k / 8] >> 8 * (k % 8) & 255));
                out.add(s.toString());
            }
            return out;
        }
    }

    private static final int[][][] WORDS = new int[2][10][1430]; // [length % 2][open brackets], bit i: bracket i opens

    public Words generateParenthesis(int n) {
        int[][] size = new int[2][10];
        size[0][0] = 1;
        WORDS[0][0][0] = 0;
        for (int p = 0; p < 2 * n; p++) {
            int[][] from = WORDS[p % 2], to = WORDS[1 - p % 2];
            int[] had = size[p % 2], has = size[1 - p % 2];
            for (int b = 0; b <= n; b++) {
                boolean possible = b < 2 * n - p;
                int opened = possible && b > 0 ? had[b - 1] : 0, closed = possible ? had[b + 1] : 0;
                if (opened > 0) open(from[b - 1], to[b], opened, 1 << p);
                System.arraycopy(from[b + 1], 0, to[b], opened, closed);
                has[b] = opened + closed;
            }
        }
        int[] words = WORDS[0][0];
        long[] text = new long[2 * size[0][0]];
        expand(words, text);
        return new Words(text, 2 * n);
    }

    private static void expand(int[] words, long[] text) {
        for (int i = 0; i < text.length; i += 2) {
            text[i] = brackets(words[i >> 1] & 255);
            text[i + 1] = brackets(words[i >> 1] >> 8);
        }
    }

    private static void open(int[] from, int[] to, int n, int bracket) {
        for (int i = 0; i < n; i++) to[i] = from[i] | bracket;
    }

    /** A bracket for each of 8 bits, set = opening; ')' is '(' + 1. */
    private static long brackets(int bits) {
        long onePerByte = bits * 0x0101010101010101L & 0x8040201008040201L;
        return 0x2929292929292929L - (onePerByte + 0x7F7F7F7F7F7F7F7FL >>> 7 & 0x0101010101010101L);
    }
}
