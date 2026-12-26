// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @out []subset = toLists($)

type subset [16]int8 // size, then the values

func subsets(nums []int) []subset {
	res := make([]subset, 1<<len(nums))
	size := 1
	for _, num := range nums {
		with := res[size : 2*size]
		copy(with, res)
		for i := range with {
			s := &with[i]
			s[0]++
			s[s[0]&15] = int8(num)
		}
		size *= 2
	}
	return res
}

func toLists(subsets []subset) [][]int {
	out := [][]int{}
	for _, s := range subsets {
		list := []int{}
		for _, x := range s[1 : 1+s[0]] {
			list = append(list, int(x))
		}
		out = append(out, list)
	}
	return out
}
