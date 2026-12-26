// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn max_depth(tree: &[lc::FlatNode]) -> i32 {
        let mut depth = vec![1i16; tree.len()]; // 0 = no node
        let mut best = 0;
        for (i, node) in tree.iter().enumerate().skip(1) {
            let d = depth[i];
            best = best.max(d);
            depth[node.left as usize] = d + 1;
            depth[node.right as usize] = d + 1;
        }
        best as i32
    }
}
