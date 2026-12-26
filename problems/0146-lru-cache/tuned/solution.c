// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
enum { HEAD = 10001 };  // after the largest key

typedef struct {
    int value;  // -1: not in the cache
    short prev, next;
} Entry;

typedef struct {
    int unused;
    Entry at[HEAD + 1];  // ring through HEAD: its next is the most, its prev the least recently used key
} LRUCache;

static void unlinkKey(LRUCache* obj, Entry* e) {
    obj->at[e->prev].next = e->next;
    obj->at[e->next].prev = e->prev;
}

static void pushFront(LRUCache* obj, int key) {
    Entry* head = &obj->at[HEAD];
    obj->at[key].prev = HEAD;
    obj->at[key].next = head->next;
    obj->at[head->next].prev = key;
    head->next = key;
}

LRUCache* lRUCacheCreate(int capacity) {
    LRUCache* obj = malloc(sizeof(LRUCache));
    obj->unused = capacity;
    memset(obj->at, -1, sizeof obj->at);
    obj->at[HEAD].prev = obj->at[HEAD].next = HEAD;
    return obj;
}

int lRUCacheGet(LRUCache* obj, int key) {
    Entry* e = &obj->at[key];
    if (e->value < 0) return -1;
    unlinkKey(obj, e);
    pushFront(obj, key);
    return e->value;
}

void lRUCachePut(LRUCache* obj, int key, int value) {
    Entry* e = &obj->at[key];
    if (e->value >= 0) {
        unlinkKey(obj, e);
    } else if (obj->unused > 0) {
        obj->unused--;
    } else {
        Entry* last = &obj->at[obj->at[HEAD].prev];
        last->value = -1;
        unlinkKey(obj, last);
    }
    e->value = value;
    pushFront(obj, key);
}

void lRUCacheFree(LRUCache* obj) { free(obj); }
