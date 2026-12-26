impl Solution {
    pub fn subsets(nums: Vec<i32>) -> Vec<Vec<i32>> {
        let mut res = Vec::with_capacity(1 << nums.len());
        Self::extend(&nums, &mut Vec::new(), &mut res);
        res
    }

    fn extend(nums: &[i32], path: &mut Vec<i32>, res: &mut Vec<Vec<i32>>) {
        res.push(path.clone());
        for (i, &x) in nums.iter().enumerate() {
            path.push(x);
            Self::extend(&nums[i + 1..], path, res);
            path.pop();
        }
    }
}
