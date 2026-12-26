// @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
// @in nums &[i32] = $
// @out = lc::tree(&$)
impl Solution {
    pub fn sorted_array_to_bst(nums: &[i32]) -> Vec<lc::FlatNode> {
        let mut part = vec![(0u16, nums.len() as u16); nums.len() + 1]; // first number and size; 0 = no node
        let mut tree = Vec::with_capacity(nums.len() + 1);
        tree.push(lc::FlatNode::default());
        for i in 1..part.len() {
            let (from, size) = part[i];
            let (smaller, next) = (size / 2, i as u16 + 1);
            let larger = size - 1 - smaller;
            let left = if smaller > 0 { next } else { 0 };
            let right = if larger > 0 { next + smaller } else { 0 };
            tree.push(lc::FlatNode { val: nums[(from + smaller) as usize], left, right });
            part[left as usize] = (from, smaller);
            part[right as usize] = (from + smaller + 1, larger);
        }
        tree
    }
}
