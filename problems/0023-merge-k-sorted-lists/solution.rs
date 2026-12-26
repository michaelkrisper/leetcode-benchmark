impl Solution {
    pub fn merge_k_lists(mut lists: Vec<Option<Box<ListNode>>>) -> Option<Box<ListNode>> {
        let k = lists.len();
        let mut step = 1;
        while step < k {
            for i in (0..k - step).step_by(2 * step) {
                lists[i] = Self::merge(lists[i].take(), lists[i + step].take());
            }
            step *= 2;
        }
        lists.into_iter().next().flatten()
    }

    fn merge(mut a: Option<Box<ListNode>>, mut b: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
        let mut dummy = Box::new(ListNode::new(0));
        let mut tail = &mut dummy;
        while let (Some(x), Some(y)) = (&a, &b) {
            let src = if x.val <= y.val { &mut a } else { &mut b };
            let mut node = src.take().unwrap();
            *src = node.next.take();
            tail.next = Some(node);
            tail = tail.next.as_mut().unwrap();
        }
        tail.next = a.or(b);
        dummy.next
    }
}
