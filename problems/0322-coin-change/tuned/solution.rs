// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
// @in coins &[i32] = $
impl Solution {
    pub fn coin_change(coins: &[i32], amount: i32) -> i32 {
        if amount == 0 {
            return 0;
        }
        let amount = amount as usize;
        let mut reach = [0u64; 10_000 / 64 + 1]; // bit a: amount a is possible with at most n coins
        let reach = &mut reach[..amount / 64 + 1];
        reach[0] = 1;
        for n in 1.. {
            let mut next = [0u64; 10_000 / 64 + 1];
            let next = &mut next[..reach.len()];
            next.copy_from_slice(reach);
            for &coin in coins {
                let coin = coin as usize;
                if coin <= amount {
                    let shift = coin % 64;
                    let target = &mut next[coin / 64..];
                    target[0] |= reach[0] << shift;
                    for (t, r) in target[1..].iter_mut().zip(reach.windows(2)) {
                        *t |= r[1] << shift | r[0] >> 1 >> (63 - shift);
                    }
                }
            }
            if next[amount / 64] >> (amount % 64) & 1 == 1 {
                return n;
            }
            if next == reach {
                return -1;
            }
            reach.copy_from_slice(next);
        }
        unreachable!()
    }
}
