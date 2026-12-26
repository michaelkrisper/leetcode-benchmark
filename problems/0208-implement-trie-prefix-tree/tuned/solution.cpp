// @algo All edges of the tree in one flat hash table (8 bytes per node) instead of 26 pointers per node: far less memory and fewer cache misses
class Trie {
    struct Edge {
        uint32_t key;    // parent node * 32 + letter, 0 = free
        uint32_t child;  // node * 2 + (a word ends here)
    };

    vector<Edge> edges;
    int bits = 10, nodes = 1;  // 2^bits slots

    Edge& slotOf(uint32_t key) {
        uint32_t i = key * 0x9E3779B1u >> (32 - bits);
        while (edges[i].key && edges[i].key != key) i = (i + 1) & ((1u << bits) - 1);
        return edges[i];
    }

    void grow() {
        bits += 2;
        for (const Edge& e : exchange(edges, vector<Edge>(1 << bits))) {
            if (e.key) slotOf(e.key) = e;
        }
    }

    // the node and whether a word ends there, 0 = not found
    uint32_t find(string_view prefix) {
        uint32_t child = 0;
        for (char c : prefix) {
            child = slotOf(child / 2 * 32 + c - 'a' + 1).child;
            if (!child) break;
        }
        return child;
    }

public:
    Trie() : edges(1024) {}

    void insert(const string& word) {
        uint32_t child = 0;
        Edge* edge = nullptr;
        for (char c : word) {
            if (nodes * 2 > 1 << bits) grow();
            uint32_t key = child / 2 * 32 + c - 'a' + 1;
            edge = &slotOf(key);
            if (!edge->key) *edge = {key, nodes++ * 2u};
            child = edge->child;
        }
        edge->child |= 1;
    }

    bool search(const string& word) {
        return find(word) & 1;
    }

    bool startsWith(const string& prefix) {
        return find(prefix);
    }
};
