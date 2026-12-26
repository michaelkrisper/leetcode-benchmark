impl Solution {
    pub fn generate_parenthesis(n: i32) -> Vec<String> {
        let mut res = Vec::new();
        Self::extend(n, 0, 0, &mut String::with_capacity(2 * n as usize), &mut res);
        res
    }

    fn extend(n: i32, opened: i32, closed: i32, prefix: &mut String, res: &mut Vec<String>) {
        if closed == n {
            res.push(prefix.clone());
            return;
        }
        if opened < n {
            prefix.push('(');
            Self::extend(n, opened + 1, closed, prefix, res);
            prefix.pop();
        }
        if closed < opened {
            prefix.push(')');
            Self::extend(n, opened, closed + 1, prefix, res);
            prefix.pop();
        }
    }
}
