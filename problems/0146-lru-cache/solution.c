typedef struct Node {
    int key, value;
    struct Node *prev, *next;
    struct Node* chain;  // next node in the same hash bucket
} Node;

typedef struct {
    int capacity, count;
    int bits;
    Node** buckets;
    Node* nodes;
    Node head;  // ring with sentinel: head.next is the most, head.prev the least recently used node
} LRUCache;

static Node** bucketOf(LRUCache* obj, int key) {
    return &obj->buckets[((unsigned)key * 2654435769u) >> (32 - obj->bits)];
}

static Node* find(LRUCache* obj, int key) {
    Node* node = *bucketOf(obj, key);
    while (node && node->key != key) node = node->chain;
    return node;
}

static void unlinkNode(Node* node) {
    node->prev->next = node->next;
    node->next->prev = node->prev;
}

static void pushFront(LRUCache* obj, Node* node) {
    node->prev = &obj->head;
    node->next = obj->head.next;
    node->next->prev = node;
    obj->head.next = node;
}

LRUCache* lRUCacheCreate(int capacity) {
    LRUCache* obj = malloc(sizeof(LRUCache));
    obj->capacity = capacity;
    obj->count = 0;
    obj->bits = 1;
    while ((1 << obj->bits) < capacity) obj->bits++;
    obj->buckets = calloc(1 << obj->bits, sizeof(Node*));
    obj->nodes = malloc(capacity * sizeof(Node));
    obj->head.prev = obj->head.next = &obj->head;
    return obj;
}

int lRUCacheGet(LRUCache* obj, int key) {
    Node* node = find(obj, key);
    if (!node) return -1;
    unlinkNode(node);
    pushFront(obj, node);
    return node->value;
}

void lRUCachePut(LRUCache* obj, int key, int value) {
    Node* node = find(obj, key);
    if (node) {
        unlinkNode(node);
    } else {
        if (obj->count < obj->capacity) {
            node = &obj->nodes[obj->count++];
        } else {
            node = obj->head.prev;  // evict and reuse
            unlinkNode(node);
            Node** link = bucketOf(obj, node->key);
            while (*link != node) link = &(*link)->chain;
            *link = node->chain;
        }
        node->key = key;
        Node** bucket = bucketOf(obj, key);
        node->chain = *bucket;
        *bucket = node;
    }
    node->value = value;
    pushFront(obj, node);
}

void lRUCacheFree(LRUCache* obj) {
    free(obj->buckets);
    free(obj->nodes);
    free(obj);
}
