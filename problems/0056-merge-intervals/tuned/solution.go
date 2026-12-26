// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals []interval = toPairs($)
// @out []interval = toRows($)
type interval struct{ start, end int32 }

func merge(intervals []interval) []interval {
	var reach [10001]int16 // 1 + furthest end of the intervals with this start, 0 = none
	for _, x := range intervals {
		reach[x.start] = max(reach[x.start], int16(x.end)+1)
	}
	res := make([]interval, 0, len(intervals))
	last := int32(-1)
	for i, r := range reach {
		start, end := int32(i), int32(r)-1
		if end <= last {
			continue // none or covered
		}
		if start > last {
			res = append(res, interval{start, end})
		}
		res[len(res)-1].end = end
		last = end
	}
	return res
}

func toPairs(rows [][]int) []interval {
	out := make([]interval, len(rows))
	for i, r := range rows {
		out[i] = interval{int32(r[0]), int32(r[1])}
	}
	return out
}

func toRows(pairs []interval) [][]int {
	out := make([][]int, len(pairs))
	for i, p := range pairs {
		out[i] = []int{int(p.start), int(p.end)}
	}
	return out
}
