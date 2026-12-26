// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists flatLists = toLists($)
// @out []int32 = lcMakeList($)

const lim = 10000

type flatLists struct {
	vals []int32 // all lists one after the other
	ends []int32 // end of each list
}

func toLists(lists []*ListNode) flatLists {
	l := flatLists{}
	for _, list := range lists {
		l.vals = append(l.vals, lcValues(list)...)
		l.ends = append(l.ends, int32(len(l.vals)))
	}
	return l
}

func mergeKLists(lists flatLists) []int32 {
	var counts [2*lim + 1]uint16
	for _, v := range lists.vals {
		counts[v+lim]++
	}
	res := make([]int32, len(lists.vals)+2)
	at := 0
	for i, count := range counts {
		v := int32(i) - lim
		res[at] = v // most values occur at most twice: no unpredictable loop
		res[at+1] = v
		for k := 2; k < int(count); k++ {
			res[at+k] = v
		}
		at += int(count)
	}
	return res[:at]
}
