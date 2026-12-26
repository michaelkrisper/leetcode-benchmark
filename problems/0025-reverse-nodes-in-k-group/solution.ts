function reverseKGroup(head: ListNode | null, k: number): ListNode | null {
    let len = 0;
    for (let cur = head; cur; cur = cur.next) len++;
    const dummy = new ListNode(0, head);
    let prev = dummy;
    for (; len >= k; len -= k) {
        const tail: ListNode = prev.next!;
        let cur: ListNode | null = tail, group: ListNode | null = null;
        for (let i = 0; i < k; i++) {
            const next: ListNode | null = cur!.next;
            cur!.next = group;
            group = cur;
            cur = next;
        }
        prev.next = group;
        tail.next = cur;
        prev = tail;
    }
    return dummy.next;
}
