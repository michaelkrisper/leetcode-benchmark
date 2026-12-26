// @algo Course graph as two flat arrays instead of a list per course: the followers are next to each other in memory; the queue is an array and appending needs no branch
// @in prerequisites [][2]uint16 = toEdges($)

// course, prerequisite
func toEdges(rows [][]int) [][2]uint16 {
	out := make([][2]uint16, len(rows))
	for i, r := range rows {
		out[i] = [2]uint16{uint16(r[0]), uint16(r[1])}
	}
	return out
}

const maxn = 2048

var (
	next  [5000]uint16 // following courses of all courses one after the other
	ready [maxn]uint16
)

func canFinish(numCourses int, prerequisites [][2]uint16) bool {
	var from [maxn + 1]uint16
	var missing [maxn]uint16
	for _, e := range prerequisites {
		missing[e[0]&(maxn-1)]++
		from[e[1]&(maxn-1)]++
	}
	for c := range numCourses {
		from[c+1] += from[c]
	}
	for _, e := range prerequisites {
		at := &from[e[1]&(maxn-1)]
		*at--
		next[*at] = e[0]
	}
	n := 0
	for c := range numCourses {
		if missing[c] == 0 {
			ready[n] = uint16(c)
			n++
		}
	}
	for i := 0; i < n; i++ {
		c := ready[i] & (maxn - 1)
		for _, course := range next[from[c]:from[c+1]] {
			left := &missing[course&(maxn-1)]
			*left--
			ready[n&(maxn-1)] = course
			if *left == 0 {
				n++
			}
		}
	}
	return n == numCourses
}
