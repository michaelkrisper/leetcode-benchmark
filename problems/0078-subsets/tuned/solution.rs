// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @in nums &[i32] = $
// @out = to_lists(&$)
type Subset = [i8; 16]; // size, then the values

fn to_lists(subsets: &[Subset]) -> Vec<Vec<i32>> {
    subsets.iter().map(|s| s[1..=s[0] as usize].iter().map(|&x| x as i32).collect()).collect()
}

impl Solution {
    pub fn subsets(nums: &[i32]) -> Vec<Subset> {
        let mut res = Vec::with_capacity(1 << nums.len());
        res.push([0; 16]);
        for &num in nums {
            let size = res.len();
            res.extend_from_within(..);
            for s in &mut res[size..] {
                s[0] += 1;
                s[s[0] as usize % 16] = num as i8;
            }
        }
        res
    }
}
