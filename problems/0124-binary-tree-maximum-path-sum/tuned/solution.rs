// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn max_path_sum(tree: &[lc::FlatNode]) -> i32 {
        let mut gain = vec![0; tree.len()]; // best path down from the node, at least 0; gain[0] = 0: no node
        let mut best = i32::MIN;
        for (i, node) in tree.iter().enumerate().skip(1).rev() {
            let (left, right) = (gain[node.left as usize], gain[node.right as usize]);
            gain[i] = 0.max(node.val + left.max(right));
            best = best.max(node.val + left + right);
        }
        best
    }
}
