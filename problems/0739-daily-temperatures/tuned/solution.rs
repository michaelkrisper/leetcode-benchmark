// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
// @in temperatures &[i32] = $
impl Solution {
    pub fn daily_temperatures(temperatures: &[i32]) -> Vec<i32> {
        let mut day = [0; 128]; // next day with each temperature - 30; place 71: no warmer day
        let mut warmer = 1u128 << 71; // temperatures that a day before could be waiting for
        let mut res = vec![0; temperatures.len()];
        for (i, (&t, res)) in (0..temperatures.len() as i32).zip(temperatures.iter().zip(&mut res)).rev() {
            let t = (t - 30) as usize % 128;
            day[71] = i;
            warmer &= !1 << t;
            *res = day[warmer.trailing_zeros() as usize % 128] - i;
            warmer |= 1 << t;
            day[t] = i;
        }
        res
    }
}
