class LRUCache {
    private static class Node {
        int key, value;
        Node prev, next;
    }

    private final int capacity;
    private final Map<Integer, Node> nodes = new HashMap<>();
    // ring with sentinel: head.next is the most, head.prev the least recently used node
    private final Node head = new Node();

    public LRUCache(int capacity) {
        this.capacity = capacity;
        head.prev = head.next = head;
    }

    public int get(int key) {
        var node = nodes.get(key);
        if (node == null) return -1;
        unlink(node);
        pushFront(node);
        return node.value;
    }

    public void put(int key, int value) {
        var node = nodes.get(key);
        if (node != null) {
            unlink(node);
        } else {
            if (nodes.size() < capacity) {
                node = new Node();
            } else {
                node = head.prev; // evict and reuse
                unlink(node);
                nodes.remove(node.key);
            }
            node.key = key;
            nodes.put(key, node);
        }
        node.value = value;
        pushFront(node);
    }

    private static void unlink(Node node) {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private void pushFront(Node node) {
        node.prev = head;
        node.next = head.next;
        node.next.prev = node;
        head.next = node;
    }
}
