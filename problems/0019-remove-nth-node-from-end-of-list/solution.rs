impl Solution {
    // Two passes: a second pointer into the list would conflict with the mutable borrow.
    pub fn remove_nth_from_end(head: Option<Box<ListNode>>, n: i32) -> Option<Box<ListNode>> {
        let mut len = 0;
        let mut cur = &head;
        while let Some(node) = cur {
            len += 1;
            cur = &node.next;
        }
        let mut dummy = Box::new(ListNode { val: 0, next: head });
        let mut prev = &mut dummy;
        for _ in 0..len - n {
            prev = prev.next.as_mut().unwrap();
        }
        prev.next = prev.next.take().and_then(|node| node.next);
        dummy.next
    }
}
