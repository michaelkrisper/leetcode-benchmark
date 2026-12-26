// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn is_valid_bst(tree: &[lc::FlatNode]) -> bool {
        let mut range = vec![(i64::MIN, i64::MAX); tree.len()]; // allowed values, exclusive; 0 = no node
        let mut ok = true;
        for (i, node) in tree.iter().enumerate().skip(1) {
            let (low, high) = range[i];
            let val = node.val as i64;
            ok &= (low < val) & (val < high);
            range[node.left as usize] = (low, val);
            range[node.right as usize] = (val, high);
        }
        ok
    }
}
