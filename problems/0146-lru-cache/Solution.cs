public class LRUCache
{
    private class Node
    {
        public int key, value;
        public Node prev, next;
    }

    private readonly int capacity;
    private readonly Dictionary<int, Node> nodes = new();
    // ring with sentinel: head.next is the most, head.prev the least recently used node
    private readonly Node head = new();

    public LRUCache(int capacity)
    {
        this.capacity = capacity;
        head.prev = head.next = head;
    }

    public int Get(int key)
    {
        if (!nodes.TryGetValue(key, out var node)) return -1;
        Unlink(node);
        PushFront(node);
        return node.value;
    }

    public void Put(int key, int value)
    {
        if (nodes.TryGetValue(key, out var node))
        {
            Unlink(node);
        }
        else
        {
            if (nodes.Count < capacity)
            {
                node = new Node();
            }
            else
            {
                node = head.prev;  // evict and reuse
                Unlink(node);
                nodes.Remove(node.key);
            }
            node.key = key;
            nodes[key] = node;
        }
        node.value = value;
        PushFront(node);
    }

    private static void Unlink(Node node)
    {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private void PushFront(Node node)
    {
        node.prev = head;
        node.next = head.next;
        node.next.prev = node;
        head.next = node;
    }
}
