function copyRandomList(head: _Node | null): _Node | null {
    // put every copy right behind its original
    for (let node = head; node; node = node.next!.next) {
        node.next = new _Node(node.val, node.next);
    }
    for (let node = head; node; node = node.next!.next) {
        if (node.random) node.next!.random = node.random.next;
    }
    // separate the two lists
    const res = head ? head.next : null;
    for (let node = head; node; node = node.next) {
        const copy: _Node = node.next!;
        node.next = copy.next;
        if (copy.next) copy.next = copy.next.next;
    }
    return res;
}
