use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn is_symmetric(root: Option<Rc<RefCell<TreeNode>>>) -> bool {
        root.is_none_or(|node| Self::is_mirror(&node.borrow().left, &node.borrow().right))
    }

    fn is_mirror(a: &Option<Rc<RefCell<TreeNode>>>, b: &Option<Rc<RefCell<TreeNode>>>) -> bool {
        match (a, b) {
            (Some(a), Some(b)) => {
                let (a, b) = (a.borrow(), b.borrow());
                a.val == b.val && Self::is_mirror(&a.left, &b.right) && Self::is_mirror(&a.right, &b.left)
            }
            (None, None) => true,
            _ => false,
        }
    }
}
