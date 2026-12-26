// @algo All edges of the tree in one flat hash table (8 bytes per node) instead of 26 pointers per node: far less memory and fewer cache misses
#[derive(Clone, Copy, Default)]
struct Edge {
    key: u32,   // parent node * 32 + letter, 0 = free
    child: u32, // node * 2 + (a word ends here)
}

struct Trie {
    edges: Vec<Edge>,
    bits: u32, // 2^bits slots
    nodes: u32,
}

impl Trie {
    fn new() -> Self {
        Trie { edges: vec![Edge::default(); 1024], bits: 10, nodes: 1 }
    }

    fn slot_of(&self, key: u32) -> usize {
        let mut i = (key.wrapping_mul(0x9E37_79B1) >> (32 - self.bits)) as usize;
        while self.edges[i].key != 0 && self.edges[i].key != key {
            i = (i + 1) % self.edges.len();
        }
        i
    }

    fn grow(&mut self) {
        self.bits += 2;
        for e in std::mem::replace(&mut self.edges, vec![Edge::default(); 1 << self.bits]) {
            if e.key != 0 {
                let slot = self.slot_of(e.key);
                self.edges[slot] = e;
            }
        }
    }

    fn insert(&mut self, word: String) {
        let (mut child, mut slot) = (0, 0);
        for c in word.bytes() {
            if self.nodes * 2 > 1 << self.bits {
                self.grow();
            }
            let key = child / 2 * 32 + (c - b'a') as u32 + 1;
            slot = self.slot_of(key);
            if self.edges[slot].key == 0 {
                self.edges[slot] = Edge { key, child: self.nodes * 2 };
                self.nodes += 1;
            }
            child = self.edges[slot].child;
        }
        self.edges[slot].child |= 1;
    }

    fn search(&self, word: String) -> bool {
        self.find(&word) & 1 == 1
    }

    fn starts_with(&self, prefix: String) -> bool {
        self.find(&prefix) != 0
    }

    /// The node and whether a word ends there, 0 = not found.
    fn find(&self, prefix: &str) -> u32 {
        let mut child = 0;
        for c in prefix.bytes() {
            child = self.edges[self.slot_of(child / 2 * 32 + (c - b'a') as u32 + 1)].child;
            if child == 0 {
                break;
            }
        }
        child
    }
}
