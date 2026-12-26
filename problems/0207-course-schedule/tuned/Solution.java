// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites int[] = Solution.flat($)
class Solution {
    private static final int[] NEXT = new int[5000], READY = new int[2001]; // NEXT: following courses of all courses one after the other

    /** course, prerequisite, course, prerequisite, ... */
    static int[] flat(int[][] rows) {
        return Arrays.stream(rows).flatMapToInt(Arrays::stream).toArray();
    }

    public boolean canFinish(int numCourses, int[] prerequisites) {
        int[] from = new int[numCourses + 1], missing = new int[numCourses], next = NEXT, ready = READY;
        for (int i = 0; i < prerequisites.length; i += 2) {
            missing[prerequisites[i]]++;
            from[prerequisites[i + 1]]++;
        }
        for (int c = 0; c < numCourses; c++) from[c + 1] += from[c];
        for (int i = 0; i < prerequisites.length; i += 2) next[--from[prerequisites[i + 1]]] = prerequisites[i];
        int n = 0;
        for (int c = 0; c < numCourses; c++) {
            ready[n] = c;
            n += missing[c] == 0 ? 1 : 0;
        }
        for (int i = 0; i < n; i++) {
            int c = ready[i];
            for (int k = from[c], end = from[c + 1]; k < end; k++) {
                int course = next[k];
                ready[n] = course;
                n += --missing[course] == 0 ? 1 : 0;
            }
        }
        return n == numCourses;
    }
}
