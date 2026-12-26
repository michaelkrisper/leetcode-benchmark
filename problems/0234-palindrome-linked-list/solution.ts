function isPalindrome(head: ListNode | null): boolean {
    let slow = head, fast = head;
    while (fast && fast.next) {
        slow = slow!.next;
        fast = fast.next.next;
    }
    // reverse the second half
    let tail: ListNode | null = null;
    while (slow) {
        const next: ListNode | null = slow.next;
        slow.next = tail;
        tail = slow;
        slow = next;
    }
    while (tail) {
        if (head!.val !== tail.val) return false;
        head = head!.next;
        tail = tail.next;
    }
    return true;
}
