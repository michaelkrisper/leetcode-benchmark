// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn right_side_view(tree: &[lc::FlatNode]) -> Vec<i32> {
        let mut depth = [0u8; 128]; // 0 = no node
        let mut view = [0; 128];
        let mut levels = 0;
        for (node, i) in tree.iter().zip(0..128).skip(1) {
            let d = depth[i] % 128;
            view[d as usize] = node.val;
            levels = levels.max(d + 1);
            depth[node.left as usize % 128] = d + 1;
            depth[node.right as usize % 128] = d + 1;
        }
        view[..levels as usize].to_vec()
    }
}
