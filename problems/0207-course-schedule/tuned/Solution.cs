// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites = Solution.Flat($)
public class Solution
{
    static readonly ushort[] next = new ushort[5000], ready = new ushort[2001]; // next: following courses of all courses one after the other

    /// <summary>course, prerequisite, course, prerequisite, ...</summary>
    public static ushort[] Flat(int[][] rows) => rows.SelectMany(r => r).Select(x => (ushort)x).ToArray();

    public bool CanFinish(int numCourses, ReadOnlySpan<ushort> prerequisites)
    {
        Span<ushort> from = stackalloc ushort[numCourses + 1], missing = stackalloc ushort[numCourses];
        from.Clear();
        missing.Clear();
        for (int i = 0; i < prerequisites.Length; i += 2)
        {
            missing[prerequisites[i]]++;
            from[prerequisites[i + 1]]++;
        }
        for (int c = 0; c < numCourses; c++) from[c + 1] += from[c];
        for (int i = 0; i < prerequisites.Length; i += 2) next[--from[prerequisites[i + 1]]] = prerequisites[i];
        int n = 0;
        for (int c = 0; c < numCourses; c++)
        {
            ready[n] = (ushort)c;
            n += missing[c] == 0 ? 1 : 0;
        }
        for (int i = 0; i < n; i++)
        {
            int c = ready[i];
            foreach (ushort course in next.AsSpan(from[c]..from[c + 1]))
            {
                ready[n] = course;
                n += --missing[course] == 0 ? 1 : 0;
            }
        }
        return n == numCourses;
    }
}
