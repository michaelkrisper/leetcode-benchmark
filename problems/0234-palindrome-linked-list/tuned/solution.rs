// @algo The list as one array: compares both ends without waiting for the next pointer (cache misses), no early exit, so SIMD applies
// @in head &[i32] = lc::values(&$)
impl Solution {
    pub fn is_palindrome(list: &[i32]) -> bool {
        let half = list.len() / 2;
        list[..half].iter().zip(list[list.len() - half..].iter().rev()).fold(0, |differences, (a, b)| differences | (a ^ b)) == 0
    }
}
