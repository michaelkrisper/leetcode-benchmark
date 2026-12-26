function canFinish(numCourses: number, prerequisites: number[][]): boolean {
    const following: number[][] = Array.from({ length: numCourses }, () => []);
    const missing: number[] = new Array(numCourses).fill(0); // open prerequisites per course
    for (const [course, before] of prerequisites) {
        following[before].push(course);
        missing[course]++;
    }
    const queue: number[] = [];
    for (let v = 0; v < numCourses; v++) {
        if (missing[v] === 0) queue.push(v);
    }
    for (let head = 0; head < queue.length; head++) {
        for (const course of following[queue[head]]) {
            if (--missing[course] === 0) queue.push(course);
        }
    }
    return queue.length === numCourses;
}
