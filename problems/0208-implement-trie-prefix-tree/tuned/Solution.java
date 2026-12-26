// @algo All edges of the tree in one flat hash table (8 bytes per node) instead of 26 pointers per node: far less memory and fewer cache misses
class Trie {
    private long[] edges = new long[1024]; // key (parent node * 32 + letter) << 32 | node * 2 + (a word ends here), 0 = free
    private int bits = 10, nodes = 1; // 2^bits slots

    private static int slotOf(long[] edges, int bits, int key) {
        int i = key * 0x9E3779B1 >>> 32 - bits;
        while (edges[i] != 0 && (int) (edges[i] >>> 32) != key) i = i + 1 & edges.length - 1;
        return i;
    }

    private void grow() {
        var larger = new long[4 * edges.length];
        bits += 2;
        for (long e : edges) {
            if (e != 0) larger[slotOf(larger, bits, (int) (e >>> 32))] = e;
        }
        edges = larger;
    }

    public void insert(String word) {
        int child = 0, slot = 0;
        for (int i = 0; i < word.length(); i++) {
            if (nodes * 2 > edges.length) grow();
            int key = child / 2 * 32 + word.charAt(i) - 'a' + 1;
            slot = slotOf(edges, bits, key);
            if (edges[slot] == 0) edges[slot] = (long) key << 32 | nodes++ * 2;
            child = (int) edges[slot];
        }
        edges[slot] |= 1;
    }

    public boolean search(String word) {
        return (find(word) & 1) == 1;
    }

    public boolean startsWith(String prefix) {
        return find(prefix) != 0;
    }

    /** The node and whether a word ends there, 0 = not found. */
    private int find(String prefix) {
        long[] edges = this.edges;
        int child = 0, bits = this.bits;
        for (int i = 0; i < prefix.length(); i++) {
            child = (int) edges[slotOf(edges, bits, child / 2 * 32 + prefix.charAt(i) - 'a' + 1)];
            if (child == 0) break;
        }
        return child;
    }
}
