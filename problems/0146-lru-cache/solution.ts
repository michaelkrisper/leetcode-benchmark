class CacheNode {
    key = 0;
    value = 0;
    prev: CacheNode = this;
    next: CacheNode = this;
}

class LRUCache {
    private capacity: number;
    private nodes = new Map<number, CacheNode>();
    // ring with sentinel: head.next is the most, head.prev the least recently used node
    private head = new CacheNode();

    constructor(capacity: number) {
        this.capacity = capacity;
    }

    get(key: number): number {
        const node = this.nodes.get(key);
        if (!node) return -1;
        this.unlink(node);
        this.pushFront(node);
        return node.value;
    }

    put(key: number, value: number): void {
        let node = this.nodes.get(key);
        if (node) {
            this.unlink(node);
        } else {
            if (this.nodes.size < this.capacity) {
                node = new CacheNode();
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
    }

    private unlink(node: CacheNode): void {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private pushFront(node: CacheNode): void {
        node.prev = this.head;
        node.next = this.head.next;
        node.next.prev = node;
        this.head.next = node;
    }
}
