impl Solution {
    pub fn swap_pairs(head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
        let mut dummy = Box::new(ListNode { val: 0, next: head });
        let mut prev = &mut dummy;
        while let Some(mut a) = prev.next.take() {
            let Some(mut b) = a.next.take() else {
                prev.next = Some(a);
                break;
            };
            a.next = b.next.take();
            b.next = Some(a);
            prev = prev.next.insert(b).next.as_mut().unwrap();
        }
        dummy.next
    }
}
