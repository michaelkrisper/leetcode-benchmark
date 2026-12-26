use std::cell::RefCell;
use std::collections::HashMap;
use std::rc::Rc;

impl Solution {
    pub fn path_sum(root: Option<Rc<RefCell<TreeNode>>>, target_sum: i32) -> i32 {
        let mut res = 0;
        let mut counts: HashMap<i64, i32> = HashMap::from([(0, 1)]); // sums of the paths from the root to the ancestors
        let mut stack = vec![(root, 0i64)];
        while let Some((node, mut total)) = stack.pop() {
            // None is a marker: the subtree of the node with this sum is done
            let Some(node) = node else {
                *counts.entry(total).or_insert(0) -= 1;
                continue;
            };
            let node = node.borrow();
            total += node.val as i64;
            res += counts.get(&(total - target_sum as i64)).unwrap_or(&0);
            *counts.entry(total).or_insert(0) += 1;
            stack.push((None, total));
            if node.left.is_some() {
                stack.push((node.left.clone(), total));
            }
            if node.right.is_some() {
                stack.push((node.right.clone(), total));
            }
        }
        res
    }
}
