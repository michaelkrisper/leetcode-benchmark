impl Solution {
    pub fn can_finish(num_courses: i32, prerequisites: Vec<Vec<i32>>) -> bool {
        let n = num_courses as usize;
        let mut following = vec![Vec::new(); n];
        let mut missing = vec![0; n]; // open prerequisites per course
        for p in &prerequisites {
            following[p[1] as usize].push(p[0] as usize);
            missing[p[0] as usize] += 1;
        }
        let mut queue: Vec<usize> = (0..n).filter(|&v| missing[v] == 0).collect();
        let mut head = 0;
        while head < queue.len() {
            for &course in &following[queue[head]] {
                missing[course] -= 1;
                if missing[course] == 0 {
                    queue.push(course);
                }
            }
            head += 1;
        }
        queue.len() == n
    }
}
