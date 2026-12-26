// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn diameter_of_binary_tree(tree: &[lc::FlatNode]) -> i32 {
        let mut height = vec![0i16; tree.len()]; // height[0] = 0: no node
        let mut best = 0;
        for (i, node) in tree.iter().enumerate().skip(1).rev() {
            let (left, right) = (height[node.left as usize], height[node.right as usize]);
            height[i] = left.max(right) + 1;
            best = best.max(left + right);
        }
        best as i32
    }
}
