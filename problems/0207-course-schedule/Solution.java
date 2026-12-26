class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        var following = new ArrayList<List<Integer>>(numCourses);
        for (int v = 0; v < numCourses; v++) following.add(new ArrayList<>());
        var missing = new int[numCourses]; // open prerequisites per course
        for (var p : prerequisites) {
            following.get(p[1]).add(p[0]);
            missing[p[0]]++;
        }
        var queue = new int[numCourses];
        int tail = 0;
        for (int v = 0; v < numCourses; v++) {
            if (missing[v] == 0) queue[tail++] = v;
        }
        for (int head = 0; head < tail; head++) {
            for (int course : following.get(queue[head])) {
                if (--missing[course] == 0) queue[tail++] = course;
            }
        }
        return tail == numCourses;
    }
}
