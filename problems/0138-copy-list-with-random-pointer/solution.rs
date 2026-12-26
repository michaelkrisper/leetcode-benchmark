use std::cell::RefCell;
use std::rc::Rc;

// LeetCode does not offer this problem in Rust; signature and shared Node type are our own.
impl Solution {
    pub fn copy_random_list(head: Option<Rc<RefCell<Node>>>) -> Option<Rc<RefCell<Node>>> {
        // put every copy right behind its original
        let mut cur = head.clone();
        while let Some(node) = cur {
            let mut node = node.borrow_mut();
            let mut copy = Node::new(node.val);
            copy.next = node.next.take();
            cur = copy.next.clone();
            node.next = Some(Rc::new(RefCell::new(copy)));
        }
        let mut cur = head.clone();
        while let Some(node) = cur {
            let node = node.borrow();
            let copy = node.next.as_ref().unwrap();
            if let Some(random) = &node.random {
                copy.borrow_mut().random = random.borrow().next.clone();
            }
            cur = copy.borrow().next.clone();
        }
        // separate the two lists
        let res = head.as_ref().and_then(|node| node.borrow().next.clone());
        let mut cur = head;
        while let Some(node) = cur {
            let copy = node.borrow_mut().next.take().unwrap();
            let rest = copy.borrow_mut().next.take();
            if let Some(next) = &rest {
                copy.borrow_mut().next = next.borrow().next.clone();
            }
            node.borrow_mut().next = rest.clone();
            cur = rest;
        }
        res
    }
}
