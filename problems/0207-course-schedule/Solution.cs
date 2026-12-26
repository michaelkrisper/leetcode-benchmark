public class Solution
{
    public bool CanFinish(int numCourses, int[][] prerequisites)
    {
        var following = new List<int>[numCourses];
        for (int v = 0; v < numCourses; v++) following[v] = new List<int>();
        var missing = new int[numCourses];  // open prerequisites per course
        foreach (var p in prerequisites)
        {
            following[p[1]].Add(p[0]);
            missing[p[0]]++;
        }
        var queue = new List<int>();
        for (int v = 0; v < numCourses; v++)
        {
            if (missing[v] == 0) queue.Add(v);
        }
        for (int head = 0; head < queue.Count; head++)
        {
            foreach (int course in following[queue[head]])
            {
                if (--missing[course] == 0) queue.Add(course);
            }
        }
        return queue.Count == numCourses;
    }
}
