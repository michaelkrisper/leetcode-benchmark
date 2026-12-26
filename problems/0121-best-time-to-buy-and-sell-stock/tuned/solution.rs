// @algo Checks blocks of 64 days with SIMD for a better profit; almost all are skipped
// @in prices &[i32] = $
impl Solution {
    pub fn max_profit(prices: &[i32]) -> i32 {
        let (mut low, mut best) = (i32::MAX / 2, 0);
        for block in prices.chunks(64) {
            let (block_low, high) = block.iter().fold((i32::MAX, 0), |(l, h), &p| (l.min(p), h.max(p)));
            if high - low.min(block_low) > best {
                for &p in block {
                    low = low.min(p);
                    best = best.max(p - low);
                }
            }
            low = low.min(block_low);
        }
        best
    }
}
