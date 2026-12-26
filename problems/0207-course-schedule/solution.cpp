class Solution {
public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> following(numCourses);
        vector<int> missing(numCourses);  // open prerequisites per course
        for (const auto& p : prerequisites) {
            following[p[1]].push_back(p[0]);
            ++missing[p[0]];
        }
        vector<int> queue;
        for (int v = 0; v < numCourses; ++v) {
            if (missing[v] == 0) queue.push_back(v);
        }
        for (size_t head = 0; head < queue.size(); ++head) {
            for (int course : following[queue[head]]) {
                if (--missing[course] == 0) queue.push_back(course);
            }
        }
        return (int)queue.size() == numCourses;
    }
};
