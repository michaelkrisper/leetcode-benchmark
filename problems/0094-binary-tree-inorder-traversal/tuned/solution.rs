// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn inorder_traversal(tree: &[lc::FlatNode]) -> Vec<i32> {
        let (mut size, mut start) = ([0; 128], [0; 128]); // nodes in the subtree, position of its first value; 0 = no node
        let mut res = vec![0; tree.len() - 1];
        for (node, i) in tree.iter().zip(0..128).skip(1).rev() {
            size[i] = size[node.left as usize % 128] + size[node.right as usize % 128] + 1;
        }
        for (node, i) in tree.iter().zip(0..128).skip(1) {
            let first = start[i];
            let at = first + size[node.left as usize % 128];
            res[at] = node.val;
            start[node.left as usize % 128] = first;
            start[node.right as usize % 128] = at + 1;
        }
        res
    }
}
