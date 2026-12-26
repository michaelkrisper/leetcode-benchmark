use std::cell::RefCell;
use std::rc::Rc;

// LeetCode does not offer this problem in Rust; signature and shared Node type are our own.
impl Solution {
    pub fn has_cycle(head: Option<Rc<RefCell<Node>>>) -> bool {
        let mut slow = head.clone();
        let mut fast = head;
        while let Some(next) = fast.and_then(|node| node.borrow().next.clone()) {
            slow = slow.and_then(|node| node.borrow().next.clone());
            fast = next.borrow().next.clone();
            if let (Some(a), Some(b)) = (&slow, &fast) {
                if Rc::ptr_eq(a, b) {
                    return true;
                }
            }
        }
        false
    }
}
