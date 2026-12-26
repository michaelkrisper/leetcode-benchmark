// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites Int32Array = Int32Array.from($.flat())
const next = new Int32Array(5000), ready = new Int32Array(2001); // next: following courses of all courses one after the other

/** prerequisites: course, prerequisite, course, prerequisite, ... */
function canFinish(numCourses: number, prerequisites: Int32Array): boolean {
    const from = new Int32Array(numCourses + 1), missing = new Int32Array(numCourses);
    for (let i = 0; i < prerequisites.length; i += 2) {
        missing[prerequisites[i]]++;
        from[prerequisites[i + 1]]++;
    }
    for (let c = 0; c < numCourses; c++) from[c + 1] += from[c];
    for (let i = 0; i < prerequisites.length; i += 2) next[--from[prerequisites[i + 1]]] = prerequisites[i];
    let n = 0;
    for (let c = 0; c < numCourses; c++) {
        if (missing[c] === 0) ready[n++] = c;
    }
    for (let i = 0; i < n; i++) {
        const c = ready[i];
        for (let k = from[c], end = from[c + 1]; k < end; k++) {
            const course = next[k];
            if (--missing[course] === 0) ready[n++] = course;
        }
    }
    return n === numCourses;
}
