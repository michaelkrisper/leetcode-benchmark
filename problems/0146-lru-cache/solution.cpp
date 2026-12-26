class LRUCache {
    struct Node {
        int key, value;
        Node *prev, *next;
    };

    size_t capacity;
    unordered_map<int, Node*> nodes;
    Node head;  // ring with sentinel: head.next is the most, head.prev the least recently used node

    void unlink(Node* node) {
        node->prev->next = node->next;
        node->next->prev = node->prev;
    }

    void pushFront(Node* node) {
        node->prev = &head;
        node->next = head.next;
        node->next->prev = node;
        head.next = node;
    }

public:
    LRUCache(int capacity) : capacity(capacity) {
        head.prev = head.next = &head;
    }

    ~LRUCache() {
        for (auto& [key, node] : nodes) delete node;
    }

    int get(int key) {
        auto it = nodes.find(key);
        if (it == nodes.end()) return -1;
        unlink(it->second);
        pushFront(it->second);
        return it->second->value;
    }

    void put(int key, int value) {
        Node* node;
        auto it = nodes.find(key);
        if (it != nodes.end()) {
            node = it->second;
            unlink(node);
        } else {
            if (nodes.size() < capacity) {
                node = new Node;
            } else {
                node = head.prev;  // evict and reuse
                unlink(node);
                nodes.erase(node->key);
            }
            node->key = key;
            nodes[key] = node;
        }
        node->value = value;
        pushFront(node);
    }
};
