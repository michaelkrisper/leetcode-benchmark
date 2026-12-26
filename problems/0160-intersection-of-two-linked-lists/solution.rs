use std::cell::RefCell;
use std::rc::Rc;

// LeetCode does not offer this problem in Rust; signature and shared Node type are our own.
impl Solution {
    pub fn get_intersection_node(
        head_a: Option<Rc<RefCell<Node>>>,
        head_b: Option<Rc<RefCell<Node>>>,
    ) -> Option<Rc<RefCell<Node>>> {
        // after switching lists both pointers have the same distance to the end
        let (mut a, mut b) = (head_a.clone(), head_b.clone());
        loop {
            match (&a, &b) {
                (None, None) => return None,
                (Some(x), Some(y)) if Rc::ptr_eq(x, y) => return a,
                _ => {}
            }
            a = match a {
                Some(node) => node.borrow().next.clone(),
                None => head_b.clone(),
            };
            b = match b {
                Some(node) => node.borrow().next.clone(),
                None => head_a.clone(),
            };
        }
    }
}
