use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn diameter_of_binary_tree(root: Option<Rc<RefCell<TreeNode>>>) -> i32 {
        // level order; backwards, children come before their parents
        let mut nodes = vec![root.unwrap()];
        let mut parent = vec![0];
        let mut i = 0;
        while i < nodes.len() {
            let node = nodes[i].clone();
            let node = node.borrow();
            for child in [&node.left, &node.right] {
                if let Some(child) = child {
                    nodes.push(child.clone());
                    parent.push(i);
                }
            }
            i += 1;
        }
        let mut height = vec![0; nodes.len()];
        let mut best = 0;
        for i in (1..nodes.len()).rev() {
            let p = parent[i];
            let arm = height[i] + 1;
            best = best.max(height[p] + arm);
            height[p] = height[p].max(arm);
        }
        best
    }
}
