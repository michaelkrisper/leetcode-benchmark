impl Solution {
    pub fn partition_labels(s: String) -> Vec<i32> {
        let mut last = [0; 26];
        for (i, c) in s.bytes().enumerate() {
            last[(c - b'a') as usize] = i;
        }
        let mut res = Vec::new();
        let (mut start, mut end) = (0, 0);
        for (i, c) in s.bytes().enumerate() {
            end = end.max(last[(c - b'a') as usize]);
            if i == end {
                res.push((end + 1 - start) as i32);
                start = i + 1;
            }
        }
        res
    }
}
