// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length
// @in s byte[] = $.getBytes(java.nio.charset.StandardCharsets.ISO_8859_1)
// @in wordDict byte[][] = $.stream().map(w -> w.getBytes(java.nio.charset.StandardCharsets.ISO_8859_1)).toArray(byte[][]::new)
import java.lang.invoke.MethodHandles;
import java.lang.invoke.VarHandle;
import java.nio.ByteOrder;

class Solution {
    private static final VarHandle INT = MethodHandles.byteArrayViewVarHandle(int[].class, ByteOrder.LITTLE_ENDIAN);
    private static final short[] HEADS = new short[2048], NEXT = new short[1000]; // words with the same hash

    /** Hash of the first and last four letters and the length of a[from..from + len). */
    private static int slotOf(byte[] a, int from, int len) {
        if (len < 4) return a[from] + a[from + len / 2] * 29 + a[from + len - 1] * 379 & 2047;
        int first = (int) INT.get(a, from), last = (int) INT.get(a, from + len - 4);
        return (int) (((long) first << 32 ^ last + len) * 0x9E3779B97F4A7C15L >>> 53);
    }

    public boolean wordBreak(byte[] s, byte[][] wordDict) {
        short[] heads = HEADS, next = NEXT;
        Arrays.fill(heads, (short) -1);
        int lens = 0, behind = 1; // bit k: a word has length k; s can be split up to k letters before the current end
        for (int w = 0; w < wordDict.length; w++) {
            byte[] word = wordDict[w];
            int slot = slotOf(word, 0, word.length);
            next[w] = heads[slot];
            heads[slot] = (short) w;
            lens |= 1 << word.length;
        }
        for (int end = 1; end <= s.length; end++) {
            behind <<= 1;
            for (int open = lens & behind; open != 0; open &= open - 1) {
                int len = Integer.numberOfTrailingZeros(open), from = end - len;
                int w = heads[slotOf(s, from, len)];
                while (w >= 0 && !Arrays.equals(wordDict[w], 0, wordDict[w].length, s, from, end)) w = next[w];
                if (w >= 0) {
                    behind |= 1;
                    break;
                }
            }
        }
        return (behind & 1) != 0;
    }
}
