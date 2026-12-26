// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root &[lc::FlatNode] = lc::flat(&$)
// @out = to_lists(&$)
struct Levels {
    vals: Vec<i32>,   // all levels one after the other
    ends: Vec<usize>, // end of each level
}

fn to_lists(l: &Levels) -> Vec<Vec<i32>> {
    let mut start = 0;
    l.ends.iter().map(|&end| l.vals[std::mem::replace(&mut start, end)..end].to_vec()).collect()
}

impl Solution {
    pub fn level_order(tree: &[lc::FlatNode]) -> Levels {
        let mut depth = [0u16; 2048]; // 0 = no node
        let mut start = [0usize; 2049];
        let mut levels = 0;
        for (node, i) in tree.iter().zip(0..2048).skip(1) {
            let d = depth[i] + 1;
            start[d as usize % 2048] += 1;
            levels = levels.max(d);
            depth[node.left as usize % 2048] = d;
            depth[node.right as usize % 2048] = d;
        }
        for d in 1..=levels as usize {
            start[d] += start[d - 1];
        }
        let ends = start[1..=levels as usize].to_vec();
        let mut vals = vec![0; tree.len() - 1];
        for (node, d) in tree.iter().zip(depth).skip(1) {
            let at = &mut start[d as usize % 2048];
            vals[*at] = node.val;
            *at += 1;
        }
        Levels { vals, ends }
    }
}
