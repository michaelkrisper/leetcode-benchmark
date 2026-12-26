// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once; bytes instead of a string
// @in s byte[] = $.getBytes(java.nio.charset.StandardCharsets.ISO_8859_1)
// @out = new String($, java.nio.charset.StandardCharsets.ISO_8859_1)
class Solution {
    private static int decodedLength(byte[] s) {
        int[] starts = new int[16], times = new int[16];
        int depth = 0, count = 0, len = 0;
        for (byte c : s) {
            if (c >= 'a') {
                len++;
            } else if (c <= '9') {
                count = 10 * count + (c - '0');
            } else if (c == '[') {
                starts[depth] = len;
                times[depth++] = count;
                count = 0;
            } else {
                int start = starts[--depth];
                len = start + (len - start) * times[depth];
            }
        }
        return len;
    }

    public byte[] decodeString(byte[] s) {
        byte[] out = new byte[decodedLength(s)];
        int[] starts = new int[16], times = new int[16];
        int depth = 0, count = 0, end = 0;
        for (byte c : s) {
            if (c >= 'a') {
                out[end++] = c;
            } else if (c <= '9') {
                count = 10 * count + (c - '0');
            } else if (c == '[') {
                starts[depth] = end;
                times[depth++] = count;
                count = 0;
            } else {
                int start = starts[--depth], have = end - start, all = have * times[depth];
                for (int n; have < all; have += n) {
                    n = Math.min(have, all - have);
                    System.arraycopy(out, start, out, start + have, n);
                }
                end = start + all;
            }
        }
        return out;
    }
}
