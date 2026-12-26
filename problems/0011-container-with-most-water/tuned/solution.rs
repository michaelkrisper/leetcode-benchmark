// @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area. The search for the next higher line runs in blocks with SIMD
// @in height &[i32] = $
impl Solution {
    pub fn max_area(height: &[i32]) -> i32 {
        let mut lines = height;
        let mut best = 0;
        while lines.len() > 1 {
            let low = lines[0].min(lines[lines.len() - 1]);
            best = best.max(low * (lines.len() as i32 - 1));
            let lower = |block: &[i32]| block.iter().fold(true, |all, &h| all & (h <= low));
            if lines[0] <= low {
                while lines.len() >= 32 && lower(&lines[..32]) {
                    lines = &lines[32..];
                }
                while !lines.is_empty() && lines[0] <= low {
                    lines = &lines[1..];
                }
            } else {
                while lines.len() >= 32 && lower(&lines[lines.len() - 32..]) {
                    lines = &lines[..lines.len() - 32];
                }
                while !lines.is_empty() && lines[lines.len() - 1] <= low {
                    lines = &lines[..lines.len() - 1];
                }
            }
        }
        best
    }
}
