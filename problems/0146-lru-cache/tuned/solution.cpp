// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
class LRUCache {
    static constexpr int HEAD = 10001;  // after the largest key
    struct Entry {
        int value = -1;  // -1: not in the cache
        short prev = HEAD, next = HEAD;
    };
    array<Entry, HEAD + 1> at;  // ring through HEAD: its next is the most, its prev the least recently used key
    int unused;

    void unlink(const Entry& e) {
        at[e.prev].next = e.next;
        at[e.next].prev = e.prev;
    }

    void pushFront(int key) {
        at[key].prev = HEAD;
        at[key].next = at[HEAD].next;
        at[at[HEAD].next].prev = key;
        at[HEAD].next = key;
    }

public:
    LRUCache(int capacity) : unused(capacity) {}

    int get(int key) {
        if (at[key].value < 0) return -1;
        unlink(at[key]);
        pushFront(key);
        return at[key].value;
    }

    void put(int key, int value) {
        if (at[key].value >= 0) {
            unlink(at[key]);
        } else if (unused > 0) {
            --unused;
        } else {
            Entry& last = at[at[HEAD].prev];
            last.value = -1;
            unlink(last);
        }
        at[key].value = value;
        pushFront(key);
    }
};
