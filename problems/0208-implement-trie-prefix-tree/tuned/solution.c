// @algo All edges of the tree in one flat hash table (8 bytes per node) instead of 26 pointers per node: far less memory and fewer cache misses
typedef struct {
    uint32_t key;    // parent node * 32 + letter, 0 = free
    uint32_t child;  // node * 2 + (a word ends here)
} Edge;

typedef struct {
    Edge* edges;
    int bits, nodes;  // 2^bits slots
} Trie;

static Edge* slotOf(const Trie* t, uint32_t key) {
    uint32_t i = key * 0x9E3779B1u >> (32 - t->bits);
    while (t->edges[i].key && t->edges[i].key != key) i = (i + 1) & ((1u << t->bits) - 1);
    return &t->edges[i];
}

Trie* trieCreate() {
    Trie* t = malloc(sizeof(Trie));
    *t = (Trie){calloc(1024, sizeof(Edge)), 10, 1};
    return t;
}

static void grow(Trie* t) {
    Trie larger = {calloc(4ull << t->bits, sizeof(Edge)), t->bits + 2, t->nodes};
    for (int i = 0; i < 1 << t->bits; i++) {
        if (t->edges[i].key) *slotOf(&larger, t->edges[i].key) = t->edges[i];
    }
    free(t->edges);
    *t = larger;
}

void trieInsert(Trie* obj, char* word) {
    uint32_t node = 0;
    Edge* edge = NULL;
    for (; *word; word++) {
        if (obj->nodes * 2 > 1 << obj->bits) grow(obj);
        uint32_t key = node * 32 + *word - 'a' + 1;
        edge = slotOf(obj, key);
        if (!edge->key) *edge = (Edge){key, obj->nodes++ * 2};
        node = edge->child / 2;
    }
    edge->child |= 1;
}

// the node and whether a word ends there, 0 = not found
static uint32_t find(const Trie* t, const char* prefix) {
    uint32_t child = 0;
    do {
        child = slotOf(t, child / 2 * 32 + *prefix - 'a' + 1)->child;
    } while (*++prefix && child);
    return child;
}

bool trieSearch(Trie* obj, char* word) {
    return find(obj, word) & 1;
}

bool trieStartsWith(Trie* obj, char* prefix) {
    return find(obj, prefix);
}

void trieFree(Trie* obj) {
    free(obj->edges);
    free(obj);
}
