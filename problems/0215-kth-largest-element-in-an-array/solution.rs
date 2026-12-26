impl Solution {
    pub fn find_kth_largest(mut nums: Vec<i32>, k: i32) -> i32 {
        // signed indices, because j can end up at -1
        let target = nums.len() as i32 - k;
        let (mut lo, mut hi) = (0, nums.len() as i32 - 1);
        while lo < hi {
            // Hoare partition around the middle element: sorted or equal values split evenly
            let pivot = nums[((lo + hi) / 2) as usize];
            let (mut i, mut j) = (lo, hi);
            while i <= j {
                while nums[i as usize] < pivot {
                    i += 1;
                }
                while nums[j as usize] > pivot {
                    j -= 1;
                }
                if i <= j {
                    nums.swap(i as usize, j as usize);
                    i += 1;
                    j -= 1;
                }
            }
            if target <= j {
                hi = j;
            } else if target >= i {
                lo = i;
            } else {
                break;
            }
        }
        nums[target as usize]
    }
}
