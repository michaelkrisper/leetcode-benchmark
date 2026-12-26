// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
const LIM: usize = 100_000;

struct MedianFinder {
    count: Vec<u16>, // of each number + LIM
    exists: Vec<u64>,
    n: usize,
    low: usize,   // lower median
    below: usize, // how many numbers are smaller
}

impl MedianFinder {
    fn new() -> Self {
        MedianFinder { count: vec![0; 2 * LIM + 1], exists: vec![0; 2 * LIM / 64 + 1], n: 0, low: 0, below: 0 }
    }

    fn next(&self, x: usize) -> usize {
        let mut w = (x + 1) / 64;
        let mut bits = self.exists[w] & !0 << ((x + 1) % 64);
        while bits == 0 {
            w += 1;
            bits = self.exists[w];
        }
        w * 64 + bits.trailing_zeros() as usize
    }

    fn previous(&self, x: usize) -> usize {
        let mut w = x / 64;
        let mut bits = self.exists[w] & ((1 << (x % 64)) - 1);
        while bits == 0 {
            w -= 1;
            bits = self.exists[w];
        }
        w * 64 + 63 - bits.leading_zeros() as usize
    }

    fn add_num(&mut self, num: i32) {
        let x = (num + LIM as i32) as usize;
        self.count[x] += 1;
        self.exists[x / 64] |= 1 << (x % 64);
        self.n += 1;
        if self.n == 1 {
            self.low = x;
            return;
        }
        self.below += (x < self.low) as usize;
        let middle = (self.n - 1) / 2;
        let same = self.count[self.low] as usize;
        if self.below > middle {
            self.low = self.previous(self.low);
            self.below -= self.count[self.low] as usize;
        } else if self.below + same <= middle {
            self.below += same;
            self.low = self.next(self.low);
        }
    }

    fn find_median(&self) -> f64 {
        let two = self.n % 2 == 0 && self.below + self.count[self.low] as usize <= self.n / 2;
        let high = if two { self.next(self.low) } else { self.low };
        (self.low + high) as f64 / 2.0 - LIM as f64
    }
}
