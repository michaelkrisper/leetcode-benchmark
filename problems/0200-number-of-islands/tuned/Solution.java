// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
// @in grid byte[][] = Solution.toBytes($)
import java.lang.invoke.MethodHandles;
import java.lang.invoke.VarHandle;
import java.nio.ByteOrder;

class Solution {
    private static final VarHandle LONG = MethodHandles.byteArrayViewVarHandle(long[].class, ByteOrder.LITTLE_ENDIAN);
    private static final int WORDS = 5; // 300 columns
    private static final char[] PARENT = new char[300 * 150];

    public int numIslands(byte[][] grid) {
        char[] parent = PARENT;
        byte[] cells = new byte[64 * WORDS];
        // cells with land, leftmost cell of each strip, number of the last strip before the word
        long[] land = new long[WORDS], first = new long[WORDS];
        int[] id = new int[WORDS];
        int strips = 0, joined = 0;
        for (byte[] line : grid) {
            System.arraycopy(line, 0, cells, 0, line.length);
            long carry = 0, carryTouch = 0;
            for (int w = 0; w < WORDS; w++) {
                long bits = pack(cells, 64 * w), rowFirst = bits & ~(bits << 1 | carry);
                carry = bits >>> 63;
                int rowId = strips - 1;
                for (int end = strips + Long.bitCount(rowFirst); strips < end; strips++) parent[strips] = (char) strips;
                long common = bits & land[w], touch = common & ~(common << 1 | carryTouch);
                carryTouch = common >>> 63;
                for (; touch != 0; touch &= touch - 1) {
                    long upTo = touch ^ (touch - 1);
                    int x = find(parent, rowId + Long.bitCount(rowFirst & upTo));
                    int y = find(parent, id[w] + Long.bitCount(first[w] & upTo));
                    if (x != y) joined++;
                    parent[Math.max(x, y)] = (char) Math.min(x, y);
                }
                land[w] = bits;
                first[w] = rowFirst;
                id[w] = rowId;
            }
        }
        return strips - joined;
    }

    private static int find(char[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }

    /** The lowest bits of 64 cells. */
    private static long pack(byte[] cells, int from) {
        long land = 0;
        for (int i = 0; i < 64; i += 8) {
            long low = (long) LONG.get(cells, from + i) & 0x0101010101010101L;
            land |= low * 0x0102040810204080L >>> 56 << i;
        }
        return land;
    }

    static byte[][] toBytes(char[][] grid) {
        return Arrays.stream(grid).map(row -> new String(row).getBytes(java.nio.charset.StandardCharsets.ISO_8859_1))
            .toArray(byte[][]::new);
    }
}
