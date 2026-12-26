// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @in preorder &[i32] = $
// @in inorder &[i32] = $
// @out = lc::tree(&$)
impl Solution {
    pub fn build_tree(preorder: &[i32], inorder: &[i32]) -> Vec<lc::FlatNode> {
        // The preorder walk goes down to the left until it reaches the next value of the inorder walk.
        let mut tree = Vec::with_capacity(preorder.len() + 1);
        tree.push(lc::FlatNode { val: i32::MIN, left: 0, right: 0 });
        let mut stack = [0u16; 3001]; // nodes without a right child yet
        let (mut top, mut j) = (0, 0);
        for (i, &val) in (1..).zip(preorder) {
            let mut parent = 0;
            while tree[stack[top] as usize].val == inorder[j] {
                parent = stack[top];
                top -= 1;
                j += 1;
            }
            if parent > 0 {
                tree[parent as usize].right = i;
            } else {
                tree[stack[top] as usize].left = i;
            }
            tree.push(lc::FlatNode { val, left: 0, right: 0 });
            top += 1;
            stack[top] = i;
        }
        tree
    }
}
