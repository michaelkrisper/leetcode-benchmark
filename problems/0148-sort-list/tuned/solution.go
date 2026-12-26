// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers

const limit, digit = 100000, 512

var vals, sorted [50000]uint32 // kept between calls

func sortList(head *ListNode) *ListNode {
	var low, high [digit]int32
	n := 0
	for node := head; node != nil; node = node.Next {
		x := uint32(node.Val + limit) // below 2^18
		vals[n] = x
		n++
		low[x%digit]++
		high[x/digit%digit]++
	}
	a, b := int32(0), int32(0)
	for v := range low {
		low[v], a = a, a+low[v]
		high[v], b = b, b+high[v]
	}
	for _, x := range vals[:n] {
		sorted[low[x%digit]] = x
		low[x%digit]++
	}
	for _, x := range sorted[:n] {
		vals[high[x/digit%digit]] = x
		high[x/digit%digit]++
	}
	node := head
	for _, x := range vals[:n] {
		node.Val = int(x) - limit
		node = node.Next
	}
	return head
}
