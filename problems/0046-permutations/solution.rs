impl Solution {
    pub fn permute(mut nums: Vec<i32>) -> Vec<Vec<i32>> {
        let mut res = Vec::new();
        Self::place(0, &mut nums, &mut res);
        res
    }

    fn place(pos: usize, nums: &mut Vec<i32>, res: &mut Vec<Vec<i32>>) {
        if pos == nums.len() {
            res.push(nums.clone());
            return;
        }
        for i in pos..nums.len() {
            nums.swap(pos, i);
            Self::place(pos + 1, nums, res);
            nums.swap(pos, i);
        }
    }
}
