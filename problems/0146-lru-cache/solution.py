class Node:
    __slots__ = ("key", "value", "prev", "next")


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}
        # ring with sentinel: head.next is the most, head.prev the least recently used node
        self.head = Node()
        self.head.prev = self.head.next = self.head

    def get(self, key: int) -> int:
        node = self.nodes.get(key)
        if node is None:
            return -1
        self.unlink(node)
        self.pushFront(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        node = self.nodes.get(key)
        if node is not None:
            self.unlink(node)
        else:
            if len(self.nodes) < self.capacity:
                node = Node()
            else:
                node = self.head.prev  # evict and reuse
                self.unlink(node)
                del self.nodes[node.key]
            node.key = key
            self.nodes[key] = node
        node.value = value
        self.pushFront(node)

    def unlink(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def pushFront(self, node: Node) -> None:
        head = self.head
        node.prev = head
        node.next = head.next
        head.next.prev = node
        head.next = node
