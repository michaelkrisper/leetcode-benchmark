// @algo Tree as an array with indices instead of pointers (parents before children): one pass through the left half, every node knows its mirror node and hands it on to the children
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn is_symmetric(tree: &[lc::FlatNode]) -> bool {
        let mut mirror = [0u16; 1024]; // opposite node; 0 = no node
        let root = tree[1];
        let end = if root.right > 0 { root.right as usize } else { tree.len() }; // the left half are the nodes 2..end
        let mut ok = (root.left == 0) == (root.right == 0);
        mirror[root.left as usize % 1024] = root.right;
        for i in 2..end {
            let (a, b) = (tree[i], tree[mirror[i % 1024] as usize]);
            ok &= (a.val == b.val) & ((a.left == 0) == (b.right == 0)) & ((a.right == 0) == (b.left == 0));
            mirror[a.left as usize % 1024] = b.right;
            mirror[a.right as usize % 1024] = b.left;
        }
        ok
    }
}
