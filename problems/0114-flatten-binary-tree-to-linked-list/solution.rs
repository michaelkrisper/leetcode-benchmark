use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn flatten(root: &mut Option<Rc<RefCell<TreeNode>>>) {
        let mut cur = root.clone();
        while let Some(node) = cur {
            let left = node.borrow_mut().left.take();
            if let Some(left) = left {
                // the right subtree follows the last pre-order node of the left subtree
                let mut last = left.clone();
                loop {
                    let next = last.borrow().right.clone();
                    match next {
                        Some(right) => last = right,
                        None => break,
                    }
                }
                last.borrow_mut().right = node.borrow_mut().right.take();
                node.borrow_mut().right = Some(left);
            }
            cur = node.borrow().right.clone();
        }
    }
}
