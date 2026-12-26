use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn lowest_common_ancestor(
        root: Option<Rc<RefCell<TreeNode>>>,
        p: Option<Rc<RefCell<TreeNode>>>,
        q: Option<Rc<RefCell<TreeNode>>>,
    ) -> Option<Rc<RefCell<TreeNode>>> {
        // Depth-first with an explicit path. Once the first node is found, res is its deepest
        // ancestor that is still on the path; the second node must be below it.
        let (root, p, q) = (root?, p?, q?);
        let mut path = vec![(root, 0)]; // node, children already visited
        let mut res: Option<Rc<RefCell<TreeNode>>> = None;
        while let Some((node, step)) = path.last_mut() {
            if *step == 0 && (Rc::ptr_eq(node, &p) || Rc::ptr_eq(node, &q)) {
                if res.is_some() {
                    return res;
                }
                res = Some(node.clone());
            }
            if *step == 2 {
                let done = res.as_ref().is_some_and(|r| Rc::ptr_eq(r, node));
                path.pop();
                if done {
                    res = path.last().map(|(parent, _)| parent.clone());
                }
                continue;
            }
            let child = if *step == 0 { node.borrow().left.clone() } else { node.borrow().right.clone() };
            *step += 1;
            if let Some(child) = child {
                path.push((child, 0));
            }
        }
        res
    }
}
