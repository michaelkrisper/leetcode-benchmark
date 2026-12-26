use std::cell::RefCell;
use std::rc::Rc;

// LeetCode does not offer this problem in Rust; signature and shared Node type are our own.
impl Solution {
    pub fn detect_cycle(head: Option<Rc<RefCell<Node>>>) -> Option<Rc<RefCell<Node>>> {
        let mut slow = head.clone()?;
        let mut fast = head.clone();
        while let Some(next) = fast.and_then(|node| node.borrow().next.clone()) {
            slow = Self::next(&slow)?;
            fast = next.borrow().next.clone();
            if fast.as_ref().is_some_and(|node| Rc::ptr_eq(node, &slow)) {
                // head and meeting point are equally far from the start of the cycle
                let mut node = head?;
                while !Rc::ptr_eq(&node, &slow) {
                    node = Self::next(&node)?;
                    slow = Self::next(&slow)?;
                }
                return Some(node);
            }
        }
        None
    }

    fn next(node: &Rc<RefCell<Node>>) -> Option<Rc<RefCell<Node>>> {
        node.borrow().next.clone()
    }
}
