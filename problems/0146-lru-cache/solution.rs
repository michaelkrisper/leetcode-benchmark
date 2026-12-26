use std::collections::HashMap;

struct Entry {
    key: i32,
    value: i32,
    prev: usize,
    next: usize,
}

struct LRUCache {
    capacity: usize,
    index: HashMap<i32, usize>,
    // ring linked by indices, entry 0 is the sentinel: its next is the most, its prev the least
    // recently used entry
    entries: Vec<Entry>,
}

impl LRUCache {
    fn new(capacity: i32) -> Self {
        let entries = vec![Entry { key: 0, value: 0, prev: 0, next: 0 }];
        LRUCache { capacity: capacity as usize, index: HashMap::new(), entries }
    }

    fn get(&mut self, key: i32) -> i32 {
        let Some(&i) = self.index.get(&key) else { return -1 };
        self.unlink(i);
        self.push_front(i);
        self.entries[i].value
    }

    fn put(&mut self, key: i32, value: i32) {
        let i = match self.index.get(&key) {
            Some(&i) => {
                self.unlink(i);
                i
            }
            None => {
                let i = if self.index.len() < self.capacity {
                    self.entries.push(Entry { key, value, prev: 0, next: 0 });
                    self.entries.len() - 1
                } else {
                    let i = self.entries[0].prev; // evict and reuse
                    self.unlink(i);
                    self.index.remove(&self.entries[i].key);
                    i
                };
                self.entries[i].key = key;
                self.index.insert(key, i);
                i
            }
        };
        self.entries[i].value = value;
        self.push_front(i);
    }

    fn unlink(&mut self, i: usize) {
        let (prev, next) = (self.entries[i].prev, self.entries[i].next);
        self.entries[prev].next = next;
        self.entries[next].prev = prev;
    }

    fn push_front(&mut self, i: usize) {
        let first = self.entries[0].next;
        self.entries[i].prev = 0;
        self.entries[i].next = first;
        self.entries[first].prev = i;
        self.entries[0].next = i;
    }
}
