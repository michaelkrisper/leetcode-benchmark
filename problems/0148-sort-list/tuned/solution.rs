// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers
impl Solution {
    pub fn sort_list(mut head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
        const LIMIT: i32 = 100_000;
        const DIGIT: u32 = 512;
        let mut vals = vec![];
        let (mut low, mut high) = ([0; DIGIT as usize], [0; DIGIT as usize]);
        let mut cur = &head;
        while let Some(node) = cur {
            let x = (node.val + LIMIT) as u32; // below 2^18
            vals.push(x);
            low[(x % DIGIT) as usize] += 1;
            high[(x / DIGIT % DIGIT) as usize] += 1;
            cur = &node.next;
        }
        for counts in [&mut low, &mut high] {
            let mut sum = 0;
            for c in counts {
                sum += std::mem::replace(c, sum);
            }
        }
        let mut sorted = vec![0; vals.len()];
        for &x in &vals {
            let slot = &mut low[(x % DIGIT) as usize];
            sorted[*slot] = x;
            *slot += 1;
        }
        for &x in &sorted {
            let slot = &mut high[(x / DIGIT % DIGIT) as usize];
            vals[*slot] = x;
            *slot += 1;
        }
        let mut cur = &mut head;
        for x in vals {
            let node = cur.as_mut().unwrap();
            node.val = x as i32 - LIMIT;
            cur = &mut node.next;
        }
        head
    }
}
