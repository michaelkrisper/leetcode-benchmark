// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals &[(i32, i32)] = $.iter().map(|v| (v[0], v[1])).collect::<Vec<_>>()
// @out = $.iter().map(|&(start, end)| vec![start, end]).collect::<Vec<_>>()
impl Solution {
    pub fn merge(intervals: &[(i32, i32)]) -> Vec<(i32, i32)> {
        let mut reach = [-1i16; 10_001]; // furthest end of the intervals with this start, -1 = none
        for &(start, end) in intervals {
            let r = &mut reach[start as usize];
            *r = (*r).max(end as i16);
        }
        let mut res = Vec::with_capacity(intervals.len());
        let mut last = (0, -1);
        for (start, &end) in (0..).zip(&reach) {
            let end = end as i32;
            if end <= last.1 {
                continue; // none or covered
            }
            if start > last.1 {
                if last.1 >= 0 {
                    res.push(last);
                }
                last.0 = start;
            }
            last.1 = end;
        }
        res.push(last);
        res
    }
}
