public class Solution
{
    public Node CopyRandomList(Node head)
    {
        // put every copy right behind its original
        for (var node = head; node != null; node = node.next.next)
        {
            node.next = new Node(node.val) { next = node.next };
        }
        for (var node = head; node != null; node = node.next.next)
        {
            if (node.random != null) node.next.random = node.random.next;
        }
        // separate the two lists
        var res = head?.next;
        for (var node = head; node != null; node = node.next)
        {
            var copy = node.next;
            node.next = copy.next;
            if (copy.next != null) copy.next = copy.next.next;
        }
        return res;
    }
}
