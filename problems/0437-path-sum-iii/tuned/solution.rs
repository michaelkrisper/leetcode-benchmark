// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root &[lc::FlatNode] = lc::flat(&$)
impl Solution {
    pub fn path_sum(tree: &[lc::FlatNode], target_sum: i32) -> i32 {
        let mut depth = [0u16; 1024]; // 0 = no node
        let mut sums = [0i64; 1025]; // sums[d]: sum of the first d nodes on the path to the current one
        let mut res = 0;
        for (node, i) in tree.iter().zip(0..1024).skip(1) {
            let d = depth[i] as usize % 1024;
            let sum = sums[d] + node.val as i64;
            let start = sum - target_sum as i64;
            res += sums[..=d].iter().map(|&s| (s == start) as i64).sum::<i64>();
            sums[d + 1] = sum;
            depth[node.left as usize % 1024] = d as u16 + 1;
            depth[node.right as usize % 1024] = d as u16 + 1;
        }
        res as i32
    }
}
