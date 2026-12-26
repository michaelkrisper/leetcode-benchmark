use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn max_path_sum(root: Option<Rc<RefCell<TreeNode>>>) -> i32 {
        let mut best = i32::MIN;
        let mut gains = Vec::new(); // best downward path sum (at least 0) of every finished subtree
        let mut stack = vec![(root, false)];
        while let Some((node, done)) = stack.pop() {
            let Some(node) = node else {
                gains.push(0);
                continue;
            };
            if done {
                let val = node.borrow().val;
                let right: i32 = gains.pop().unwrap();
                let left: i32 = gains.pop().unwrap();
                best = best.max(val + left + right);
                gains.push(0.max(val + left.max(right)));
            } else {
                let left = node.borrow().left.clone();
                let right = node.borrow().right.clone();
                stack.push((Some(node), true));
                stack.push((right, false));
                stack.push((left, false));
            }
        }
        best
    }
}
