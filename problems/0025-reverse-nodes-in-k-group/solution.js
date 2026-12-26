/**
 * @param {ListNode} head
 * @param {number} k
 * @return {ListNode}
 */
var reverseKGroup = function (head, k) {
    let len = 0;
    for (let cur = head; cur; cur = cur.next) len++;
    const dummy = new ListNode(0, head);
    let prev = dummy;
    for (; len >= k; len -= k) {
        const tail = prev.next;
        let cur = tail, group = null;
        for (let i = 0; i < k; i++) {
            const next = cur.next;
            cur.next = group;
            group = cur;
            cur = next;
        }
        prev.next = group;
        tail.next = cur;
        prev = tail;
    }
    return dummy.next;
};
