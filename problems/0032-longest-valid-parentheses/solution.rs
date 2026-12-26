impl Solution {
    pub fn longest_valid_parentheses(s: String) -> i32 {
        let mut best = 0;
        let mut stack = vec![-1]; // indices of unmatched '(' on top of the last unmatched ')'
        for (i, c) in s.bytes().enumerate() {
            let i = i as i32;
            if c == b'(' {
                stack.push(i);
                continue;
            }
            stack.pop();
            match stack.last() {
                Some(&start) => best = best.max(i - start),
                None => stack.push(i),
            }
        }
        best
    }
}
