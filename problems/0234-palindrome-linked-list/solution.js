/**
 * @param {ListNode} head
 * @return {boolean}
 */
var isPalindrome = function (head) {
    let slow = head, fast = head;
    while (fast && fast.next) {
        slow = slow.next;
        fast = fast.next.next;
    }
    // reverse the second half
    let tail = null;
    while (slow) {
        const next = slow.next;
        slow.next = tail;
        tail = slow;
        slow = next;
    }
    while (tail) {
        if (head.val !== tail.val) return false;
        head = head.next;
        tail = tail.next;
    }
    return true;
};
