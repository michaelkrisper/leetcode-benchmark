impl Solution {
    pub fn coin_change(coins: Vec<i32>, amount: i32) -> i32 {
        let n = amount as usize;
        let mut fewest = vec![amount + 1; n + 1];
        fewest[0] = 0;
        for coin in coins {
            let coin = coin as usize;
            for i in coin..=n {
                fewest[i] = fewest[i].min(fewest[i - coin] + 1);
            }
        }
        if fewest[n] <= amount { fewest[n] } else { -1 }
    }
}
