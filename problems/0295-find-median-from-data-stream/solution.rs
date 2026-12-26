use std::cmp::Reverse;
use std::collections::BinaryHeap;

struct MedianFinder {
    small: BinaryHeap<i32>, // smaller half, at most one element more
    large: BinaryHeap<Reverse<i32>>, // larger half
}

impl MedianFinder {
    fn new() -> Self {
        MedianFinder { small: BinaryHeap::new(), large: BinaryHeap::new() }
    }

    fn add_num(&mut self, num: i32) {
        self.small.push(num);
        self.large.push(Reverse(self.small.pop().unwrap()));
        if self.large.len() > self.small.len() {
            self.small.push(self.large.pop().unwrap().0);
        }
    }

    fn find_median(&self) -> f64 {
        let low = *self.small.peek().unwrap();
        if self.small.len() > self.large.len() {
            return low as f64;
        }
        (low + self.large.peek().unwrap().0) as f64 / 2.0
    }
}
