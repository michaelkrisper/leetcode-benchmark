impl Solution {
    pub fn can_partition(nums: Vec<i32>) -> bool {
        let total: i32 = nums.iter().sum();
        if total % 2 != 0 {
            return false;
        }
        let half = total as usize / 2;
        let mut possible = vec![0u64; half / 64 + 1]; // bit s: s is a sum of a subset
        possible[0] = 1;
        for x in nums {
            let (skip, shift) = (x as usize / 64, x % 64);
            for w in (skip..possible.len()).rev() {
                let mut moved = possible[w - skip] << shift;
                if shift > 0 && w > skip {
                    moved |= possible[w - skip - 1] >> (64 - shift);
                }
                possible[w] |= moved;
            }
        }
        possible[half / 64] >> (half % 64) & 1 == 1
    }
}
