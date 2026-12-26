struct MinStack {
    vals: Vec<i32>,
    mins: Vec<i32>, // mins[i] = minimum of vals[0..=i]
}

impl MinStack {
    fn new() -> Self {
        MinStack { vals: Vec::new(), mins: Vec::new() }
    }

    fn push(&mut self, val: i32) {
        self.vals.push(val);
        self.mins.push(self.mins.last().map_or(val, |&min| min.min(val)));
    }

    fn pop(&mut self) {
        self.vals.pop();
        self.mins.pop();
    }

    fn top(&self) -> i32 {
        self.vals[self.vals.len() - 1]
    }

    fn get_min(&self) -> i32 {
        self.mins[self.mins.len() - 1]
    }
}
