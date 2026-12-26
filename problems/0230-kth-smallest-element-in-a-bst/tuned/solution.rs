// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn kth_smallest(tree: &[lc::FlatNode], k: i32) -> i32 {
        let mut size = vec![0i16; tree.len()]; // nodes in the subtree; size[0] = 0: no node
        for (i, node) in tree.iter().enumerate().skip(1).rev() {
            size[i] = size[node.left as usize] + size[node.right as usize] + 1;
        }
        let (mut k, mut node) = (k as i16, tree[1]);
        loop {
            let smaller = size[node.left as usize];
            if k == smaller + 1 {
                return node.val;
            }
            if k <= smaller {
                node = tree[node.left as usize];
            } else {
                k -= smaller + 1;
                node = tree[node.right as usize];
            }
        }
    }
}
