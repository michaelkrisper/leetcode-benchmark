/**
 * @param {number} capacity
 */
var LRUCache = function (capacity) {
    this.capacity = capacity;
    this.nodes = new Map();
    // ring with sentinel: head.next is the most, head.prev the least recently used node
    this.head = { key: 0, value: 0, prev: null, next: null };
    this.head.prev = this.head.next = this.head;
};

/**
 * @param {number} key
 * @return {number}
 */
LRUCache.prototype.get = function (key) {
    const node = this.nodes.get(key);
    if (!node) return -1;
    this.unlink(node);
    this.pushFront(node);
    return node.value;
};

/**
 * @param {number} key
 * @param {number} value
 * @return {void}
 */
LRUCache.prototype.put = function (key, value) {
    let node = this.nodes.get(key);
    if (node) {
        this.unlink(node);
    } else {
        if (this.nodes.size < this.capacity) {
            node = { key, value, prev: null, next: null };
        } else {
            node = this.head.prev; // evict and reuse
            this.unlink(node);
            this.nodes.delete(node.key);
        }
        node.key = key;
        this.nodes.set(key, node);
    }
    node.value = value;
    this.pushFront(node);
};

LRUCache.prototype.unlink = function (node) {
    node.prev.next = node.next;
    node.next.prev = node.prev;
};

LRUCache.prototype.pushFront = function (node) {
    node.prev = this.head;
    node.next = this.head.next;
    node.next.prev = node;
    this.head.next = node;
};
