impl Solution {
    pub fn reverse_k_group(head: Option<Box<ListNode>>, k: i32) -> Option<Box<ListNode>> {
        let mut len = 0;
        let mut cur = &head;
        while let Some(node) = cur {
            len += 1;
            cur = &node.next;
        }
        let mut dummy = Box::new(ListNode::new(0));
        let mut tail = &mut dummy;
        let mut rest = head;
        for _ in 0..len / k {
            let mut group = None;
            for _ in 0..k {
                let mut node = rest.unwrap();
                rest = node.next.take();
                node.next = group;
                group = Some(node);
            }
            tail.next = group;
            // Box has a single owner, so the group's last node can only be reached by walking.
            for _ in 0..k {
                tail = tail.next.as_mut().unwrap();
            }
        }
        tail.next = rest;
        dummy.next
    }
}
