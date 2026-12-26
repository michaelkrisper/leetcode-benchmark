// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
class LRUCache {
    private static final int HEAD = 10001; // after the largest key

    private final int[] value = new int[HEAD + 1]; // -1: not in the cache
    // ring through HEAD: its next is the most, its prev the least recently used key
    private final short[] prev = new short[HEAD + 1], next = new short[HEAD + 1];
    private int unused;

    public LRUCache(int capacity) {
        unused = capacity;
        Arrays.fill(value, -1);
        prev[HEAD] = next[HEAD] = HEAD;
    }

    public int get(int key) {
        int v = value[key];
        if (v >= 0) {
            unlink(key);
            pushFront(key);
        }
        return v;
    }

    public void put(int key, int v) {
        if (value[key] >= 0) {
            unlink(key);
        } else if (unused > 0) {
            unused--;
        } else {
            int last = prev[HEAD];
            value[last] = -1;
            unlink(last);
        }
        value[key] = v;
        pushFront(key);
    }

    private void unlink(int key) {
        next[prev[key]] = next[key];
        prev[next[key]] = prev[key];
    }

    private void pushFront(int key) {
        short first = next[HEAD];
        prev[key] = HEAD;
        next[key] = first;
        prev[first] = (short) key;
        next[HEAD] = (short) key;
    }
}
