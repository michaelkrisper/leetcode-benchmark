// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
const HEAD: usize = 10_001; // after the largest key

#[derive(Clone, Copy)]
struct Entry {
    value: i32, // -1: not in the cache
    prev: u16,
    next: u16,
}

struct LRUCache {
    at: Box<[Entry; HEAD + 1]>, // ring through HEAD: its next is the most, its prev the least recently used key
    unused: i32,
}

impl LRUCache {
    fn new(capacity: i32) -> Self {
        let empty = Entry { value: -1, prev: HEAD as u16, next: HEAD as u16 };
        LRUCache { at: Box::new([empty; HEAD + 1]), unused: capacity }
    }

    fn get(&mut self, key: i32) -> i32 {
        let key = key as usize;
        let e = self.at[key];
        if e.value >= 0 {
            self.unlink(e);
            self.push_front(key);
        }
        e.value
    }

    fn put(&mut self, key: i32, value: i32) {
        let key = key as usize;
        let e = self.at[key];
        if e.value >= 0 {
            self.unlink(e);
        } else if self.unused > 0 {
            self.unused -= 1;
        } else {
            let last = self.at[HEAD].prev as usize;
            self.at[last].value = -1;
            self.unlink(self.at[last]);
        }
        self.at[key].value = value;
        self.push_front(key);
    }

    fn unlink(&mut self, e: Entry) {
        self.at[e.prev as usize].next = e.next;
        self.at[e.next as usize].prev = e.prev;
    }

    fn push_front(&mut self, key: usize) {
        let first = self.at[HEAD].next;
        self.at[key].prev = HEAD as u16;
        self.at[key].next = first;
        self.at[first as usize].prev = key as u16;
        self.at[HEAD].next = key as u16;
    }
}
