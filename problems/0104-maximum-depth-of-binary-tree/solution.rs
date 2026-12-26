use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn max_depth(root: Option<Rc<RefCell<TreeNode>>>) -> i32 {
        // level by level: recursion could get 10^4 calls deep
        let mut depth = 0;
        let mut level: Vec<_> = root.into_iter().collect();
        while !level.is_empty() {
            depth += 1;
            let mut next = Vec::new();
            for node in &level {
                let node = node.borrow();
                next.extend(node.left.clone());
                next.extend(node.right.clone());
            }
            level = next;
        }
        depth
    }
}
