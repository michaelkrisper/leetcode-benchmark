// @algo Works in blocks of 32 bars: if the whole block is below the current level, its water is just width * level - sum (SIMD), only blocks with a new maximum are walked bar by bar
// @in height &[i32] = $
/// Water on the way to the highest bar.
fn side<'a>(blocks: impl Iterator<Item = &'a [i32]>, backwards: bool) -> i32 {
    let (mut level, mut water) = (0, 0);
    for block in blocks {
        let (high, sum) = block.iter().fold((0, 0), |(high, sum), &h| (h.max(high), sum + h));
        water -= sum;
        if high <= level {
            water += level * block.len() as i32;
            continue;
        }
        let mut step = |h: &i32| {
            level = level.max(*h);
            water += level;
        };
        if backwards { block.iter().rev().for_each(step) } else { block.iter().for_each(&mut step) }
    }
    water
}

impl Solution {
    pub fn trap(height: &[i32]) -> i32 {
        let top = height.iter().fold(0, |top, &h| top.max(h));
        let highest = height.iter().position(|&h| h == top).unwrap();
        side(height[..highest].chunks(32), false) + side(height[highest + 1..].rchunks(32), true)
    }
}
