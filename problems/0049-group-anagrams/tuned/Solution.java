// @algo Counts the letters of a word in three longs (26 counters of 7 bits) and looks the counts up in a flat hash table; the groups are stored one after the other in one array
// @out Solution.Groups = $.toLists()
class Solution {
    /** All groups one after the other and the end of each group. */
    record Groups(String[] strs, int[] ends) {
        List<List<String>> toLists() {
            var out = new ArrayList<List<String>>();
            for (int i = 0, start = 0; i < ends.length; start = ends[i++]) out.add(List.of(strs).subList(start, ends[i]));
            return out;
        }
    }

    private static final int MAXN = 10000, SLOTS = 1 << 15;
    private static final long[] A = new long[32], B = new long[32], C = new long[32]; // letter & 31 -> counter + 1
    private static final long[] COUNTS = new long[3 * MAXN];
    private static final short[] TABLE = new short[SLOTS], GROUP = new short[MAXN]; // TABLE: number of the group + 1

    static {
        for (int c = 0; c < 26; c++) (c < 9 ? A : c < 18 ? B : C)[c + 1] = 1L << 7 * (c % 9);
    }

    public Groups groupAnagrams(String[] strs) {
        short[] table = TABLE, group = GROUP;
        int[] starts = new int[strs.length + 1];
        int size = 0;
        Arrays.fill(table, (short) 0);
        for (int i = 0; i < strs.length; i++) {
            int g = find(strs[i], table, size);
            if (g == size) size++;
            group[i] = (short) g;
            starts[g + 1]++;
        }
        for (int g = 0; g < size; g++) starts[g + 1] += starts[g];
        var res = new Groups(new String[strs.length], Arrays.copyOfRange(starts, 1, size + 1));
        for (int i = 0; i < strs.length; i++) res.strs[starts[group[i]]++] = strs[i];
        return res;
    }

    /** Number of the group with the same letters, size for a new one. */
    private static int find(String s, short[] table, int size) {
        long a = 0, b = 0, c = 0;
        for (int j = 0; j < s.length(); j++) {
            int letter = s.charAt(j) & 31;
            a += A[letter];
            b += B[letter];
            c += C[letter];
        }
        int slot = (int) (a * 0x9E3779B97F4A7C15L + b * 0xC2B2AE3D27D4EB4FL + c * 0x165667B19E3779F9L >>> 49);
        for (; table[slot] != 0; slot = (slot + 1) % SLOTS) {
            int g = table[slot] - 1;
            if (COUNTS[3 * g] == a && COUNTS[3 * g + 1] == b && COUNTS[3 * g + 2] == c) return g;
        }
        COUNTS[3 * size] = a;
        COUNTS[3 * size + 1] = b;
        COUNTS[3 * size + 2] = c;
        table[slot] = (short) (size + 1);
        return size;
    }
}
