// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites &[[u16; 2]] = to_edges(&$)
/// course, prerequisite
fn to_edges(rows: &[Vec<i32>]) -> Vec<[u16; 2]> {
    rows.iter().map(|r| [r[0] as u16, r[1] as u16]).collect()
}

impl Solution {
    pub fn can_finish(num_courses: i32, prerequisites: &[[u16; 2]]) -> bool {
        const N: usize = 2048;
        let count = num_courses as usize;
        let mut from = [0u16; N + 1];
        let mut missing = [0u16; N];
        for &[course, before] in prerequisites {
            missing[course as usize % N] += 1;
            from[before as usize % N] += 1;
        }
        for c in 0..count {
            from[c + 1] += from[c];
        }
        // following courses of all courses one after the other
        let mut next = vec![0u16; prerequisites.len()];
        for &[course, before] in prerequisites {
            let at = &mut from[before as usize % N];
            *at -= 1;
            next[*at as usize] = course;
        }
        let mut ready = [0u16; N];
        let mut n = 0;
        for c in 0..count {
            ready[n % N] = c as u16;
            n += (missing[c] == 0) as usize;
        }
        let mut i = 0;
        while i < n {
            let c = ready[i] as usize % N;
            for &course in &next[from[c] as usize..from[c + 1] as usize] {
                ready[n % N] = course;
                let left = &mut missing[course as usize % N];
                *left -= 1;
                n += (*left == 0) as usize;
            }
            i += 1;
        }
        n == count
    }
}
