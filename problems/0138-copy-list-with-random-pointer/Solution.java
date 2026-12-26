class Solution {
    public Node copyRandomList(Node head) {
        if (head == null) return null;
        // put every copy right behind its original
        for (var node = head; node != null; node = node.next.next) {
            var copy = new Node(node.val);
            copy.next = node.next;
            node.next = copy;
        }
        for (var node = head; node != null; node = node.next.next) {
            if (node.random != null) node.next.random = node.random.next;
        }
        // separate the two lists
        var res = head.next;
        for (var node = head; node != null; node = node.next) {
            var copy = node.next;
            node.next = copy.next;
            if (copy.next != null) copy.next = copy.next.next;
        }
        return res;
    }
}
