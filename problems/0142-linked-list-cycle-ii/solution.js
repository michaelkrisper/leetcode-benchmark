/**
 * @param {ListNode} head
 * @return {ListNode}
 */
var detectCycle = function (head) {
    let slow = head, fast = head;
    while (fast && fast.next) {
        slow = slow.next;
        fast = fast.next.next;
        if (slow === fast) {
            // head and meeting point are equally far from the start of the cycle
            while (head !== slow) {
                head = head.next;
                slow = slow.next;
            }
            return head;
        }
    }
    return null;
};
