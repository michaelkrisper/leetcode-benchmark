impl Solution {
    // Finds the middle by counting: slow and fast pointers would conflict with the mutable borrow.
    pub fn is_palindrome(mut head: Option<Box<ListNode>>) -> bool {
        let mut len = 0;
        let mut cur = &head;
        while let Some(node) = cur {
            len += 1;
            cur = &node.next;
        }
        let mut mid = &mut head;
        for _ in 0..len / 2 {
            mid = &mut mid.as_mut().unwrap().next;
        }
        // reverse the second half
        let mut rest = mid.take();
        let mut tail = None;
        while let Some(mut node) = rest {
            rest = node.next.take();
            node.next = tail;
            tail = Some(node);
        }
        let (mut a, mut b) = (&head, &tail);
        while let (Some(x), Some(y)) = (a, b) {
            if x.val != y.val {
                return false;
            }
            a = &x.next;
            b = &y.next;
        }
        true
    }
}
