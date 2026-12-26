func canFinish(numCourses int, prerequisites [][]int) bool {
	following := make([][]int, numCourses)
	missing := make([]int, numCourses) // open prerequisites per course
	for _, p := range prerequisites {
		following[p[1]] = append(following[p[1]], p[0])
		missing[p[0]]++
	}
	queue := []int{}
	for v, k := range missing {
		if k == 0 {
			queue = append(queue, v)
		}
	}
	for head := 0; head < len(queue); head++ {
		for _, course := range following[queue[head]] {
			missing[course]--
			if missing[course] == 0 {
				queue = append(queue, course)
			}
		}
	}
	return len(queue) == numCourses
}
