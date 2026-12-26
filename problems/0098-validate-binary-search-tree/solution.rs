use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn is_valid_bst(root: Option<Rc<RefCell<TreeNode>>>) -> bool {
        // in-order values must increase; iterative because the tree can be 10^4 levels deep
        let mut prev = i64::MIN;
        let mut stack = Vec::new();
        let mut cur = root;
        while cur.is_some() || !stack.is_empty() {
            while let Some(node) = cur {
                cur = node.borrow().left.clone();
                stack.push(node);
            }
            let node = stack.pop().unwrap();
            let val = node.borrow().val as i64;
            if val <= prev {
                return false;
            }
            prev = val;
            cur = node.borrow().right.clone();
        }
        true
    }
}
