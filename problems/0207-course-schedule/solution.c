bool canFinish(int numCourses, int** prerequisites, int prerequisitesSize, int* prerequisitesColSize) {
    // edges as linked lists: first[v] is the first pair with prerequisite v, next[e] the one after pair e
    int* first = malloc(numCourses * sizeof(int));
    int* next = malloc(prerequisitesSize * sizeof(int));
    int* missing = calloc(numCourses, sizeof(int));  // open prerequisites per course
    int* queue = malloc(numCourses * sizeof(int));
    for (int v = 0; v < numCourses; v++) first[v] = -1;
    for (int e = 0; e < prerequisitesSize; e++) {
        int course = prerequisites[e][0], before = prerequisites[e][1];
        next[e] = first[before];
        first[before] = e;
        missing[course]++;
    }
    int head = 0, tail = 0;
    for (int v = 0; v < numCourses; v++) {
        if (missing[v] == 0) queue[tail++] = v;
    }
    while (head < tail) {
        for (int e = first[queue[head++]]; e >= 0; e = next[e]) {
            int course = prerequisites[e][0];
            if (--missing[course] == 0) queue[tail++] = course;
        }
    }
    free(first);
    free(next);
    free(missing);
    free(queue);
    return tail == numCourses;
}
