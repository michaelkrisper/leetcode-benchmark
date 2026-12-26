impl Solution {
    pub fn sort_list(mut head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
        // bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
        let mut runs: [Option<Box<ListNode>>; 32] = Default::default();
        while let Some(mut node) = head {
            head = node.next.take();
            let mut run = Some(node);
            let mut i = 0;
            while runs[i].is_some() {
                run = Self::merge(runs[i].take(), run);
                i += 1;
            }
            runs[i] = run;
        }
        let mut res = None;
        for run in runs {
            res = Self::merge(run, res);
        }
        res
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
