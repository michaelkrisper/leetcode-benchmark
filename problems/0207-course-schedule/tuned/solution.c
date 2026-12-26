// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites Edges = toEdges($)
typedef struct {
    unsigned short (*at)[2];  // course, prerequisite
    int size;
} Edges;

static Edges toEdges(int** rows, int n, int* cols) {
    Edges e = {malloc((n + 1) * sizeof *e.at), n};
    for (int i = 0; i < n; i++) e.at[i][0] = rows[i][0], e.at[i][1] = rows[i][1];
    return e;
}

bool canFinish(int numCourses, Edges prerequisites) {
    static unsigned short next[5000], ready[2001];  // following courses of all courses one after the other
    unsigned short from[2001] = {0}, missing[2000] = {0};
    for (int i = 0; i < prerequisites.size; i++) {
        missing[prerequisites.at[i][0]]++;
        from[prerequisites.at[i][1]]++;
    }
    for (int c = 0; c < numCourses; c++) from[c + 1] += from[c];
    for (int i = 0; i < prerequisites.size; i++) next[--from[prerequisites.at[i][1]]] = prerequisites.at[i][0];
    int n = 0;
    for (int c = 0; c < numCourses; c++) {
        ready[n] = c;
        n += !missing[c];
    }
    for (int i = 0; i < n; i++) {
        for (int k = from[ready[i]], end = from[ready[i] + 1]; k < end; k++) {
            ready[n] = next[k];
            n += !--missing[next[k]];
        }
    }
    return n == numCourses;
}
