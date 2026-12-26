impl Solution {
    pub fn combination_sum(mut candidates: Vec<i32>, target: i32) -> Vec<Vec<i32>> {
        candidates.sort_unstable();
        let mut res = Vec::new();
        Self::extend(&candidates, target, &mut Vec::new(), &mut res);
        res
    }

    fn extend(candidates: &[i32], left: i32, path: &mut Vec<i32>, res: &mut Vec<Vec<i32>>) {
        if left == 0 {
            res.push(path.clone());
            return;
        }
        for (i, &c) in candidates.iter().enumerate() {
            if c > left {
                break;
            }
            path.push(c);
            Self::extend(&candidates[i..], left - c, path, res);
            path.pop();
        }
    }
}
