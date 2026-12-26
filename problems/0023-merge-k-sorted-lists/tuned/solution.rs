// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists &Lists = to_lists(&$)
// @out = lc::list(&$)
struct Lists {
    vals: Vec<i32>, // all lists one after the other
    #[allow(dead_code)]
    ends: Vec<usize>, // end of each list
}

fn to_lists(lists: &[Option<Box<ListNode>>]) -> Lists {
    let mut l = Lists { vals: vec![], ends: vec![] };
    for list in lists {
        l.vals.extend(lc::values(list));
        l.ends.push(l.vals.len());
    }
    l
}

impl Solution {
    pub fn merge_k_lists(lists: &Lists) -> Vec<i32> {
        const LIM: i32 = 10_000;
        let mut counts = [0u16; 2 * LIM as usize + 1];
        for v in &lists.vals {
            counts[(v + LIM) as usize] += 1;
        }
        let mut res = vec![0; lists.vals.len() + 2];
        let mut at = 0;
        for (v, &count) in (-LIM..).zip(&counts) {
            res[at] = v; // most values occur at most twice: no unpredictable loop
            res[at + 1] = v;
            if count > 2 {
                res[at + 2..at + count as usize].fill(v);
            }
            at += count as usize;
        }
        res.truncate(at);
        res
    }
}
