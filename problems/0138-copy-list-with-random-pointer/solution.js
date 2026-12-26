/**
 * @param {_Node} head
 * @return {_Node}
 */
var copyRandomList = function (head) {
    // put every copy right behind its original
    for (let node = head; node; node = node.next.next) {
        node.next = new _Node(node.val, node.next);
    }
    for (let node = head; node; node = node.next.next) {
        if (node.random) node.next.random = node.random.next;
    }
    // separate the two lists
    const res = head ? head.next : null;
    for (let node = head; node; node = node.next) {
        const copy = node.next;
        node.next = copy.next;
        if (copy.next) copy.next = copy.next.next;
    }
    return res;
};
