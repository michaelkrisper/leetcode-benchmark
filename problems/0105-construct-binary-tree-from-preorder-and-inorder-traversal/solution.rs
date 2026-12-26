use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn build_tree(preorder: Vec<i32>, inorder: Vec<i32>) -> Option<Rc<RefCell<TreeNode>>> {
        let root = Rc::new(RefCell::new(TreeNode::new(preorder[0])));
        let mut stack = vec![root.clone()]; // nodes whose right subtree is still open
        let mut j = 0;
        for &val in &preorder[1..] {
            let node = Rc::new(RefCell::new(TreeNode::new(val)));
            let mut parent = stack[stack.len() - 1].clone();
            if parent.borrow().val != inorder[j] {
                parent.borrow_mut().left = Some(node.clone());
            } else {
                while !stack.is_empty() && stack[stack.len() - 1].borrow().val == inorder[j] {
                    parent = stack.pop().unwrap();
                    j += 1;
                }
                parent.borrow_mut().right = Some(node.clone());
            }
            stack.push(node);
        }
        Some(root)
    }
}
