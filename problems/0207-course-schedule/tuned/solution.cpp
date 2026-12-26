// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites = toEdges($)
using Edge = array<unsigned short, 2>;  // course, prerequisite

vector<Edge> toEdges(const vector<vector<int>>& rows) {
    vector<Edge> out;
    for (const auto& r : rows) out.push_back({(unsigned short)r[0], (unsigned short)r[1]});
    return out;
}

class Solution {
    array<unsigned short, 5000> next;  // following courses of all courses one after the other
    array<unsigned short, 2001> ready;

public:
    bool canFinish(int numCourses, span<const Edge> prerequisites) {
        array<unsigned short, 2001> from{}, missing{};
        for (auto [course, before] : prerequisites) ++missing[course], ++from[before];
        partial_sum(from.begin(), from.begin() + numCourses + 1, from.begin());
        for (auto [course, before] : prerequisites) next[--from[before]] = course;
        int n = 0;
        for (int c = 0; c < numCourses; ++c) {
            ready[n] = c;
            n += !missing[c];
        }
        for (int i = 0; i < n; ++i) {
            for (int k = from[ready[i]], end = from[ready[i] + 1]; k < end; ++k) {
                ready[n] = next[k];
                n += !--missing[next[k]];
            }
        }
        return n == numCourses;
    }
};
