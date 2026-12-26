# @algo Same as the normal solution: lists only for courses that have followers were slower with the JIT
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        following = [[] for _ in range(numCourses)]
        missing = [0] * numCourses  # open prerequisites per course
        for course, before in prerequisites:
            following[before].append(course)
            missing[course] += 1
        queue = [v for v in range(numCourses) if missing[v] == 0]
        for v in queue:
            for course in following[v]:
                missing[course] -= 1
                if missing[course] == 0:
                    queue.append(course)
        return len(queue) == numCourses
