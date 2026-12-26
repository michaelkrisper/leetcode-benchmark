// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
// @in nums []int32 = lcInt32s($)
// @in target int32 = int32($)

const bits = 18

type filter struct {
	words [1 << (bits - 5)]uint32
}

func slot(x int32, mul uint32) (word, bit uint32) {
	h := uint32(x) * mul >> (32 - bits)
	return h >> 5, h & 31
}

func (f *filter) add(x int32, mul uint32) {
	w, b := slot(x, mul)
	f.words[w] |= 1 << b
}

func (f *filter) has(x int32, mul uint32) int {
	w, b := slot(x, mul)
	return int(f.words[w] >> b & 1)
}

func twoSum(nums []int32, target int32) []int {
	const mul1, mul2 = 2654435769, 3266489917
	var first, second filter
	var cand [10000]int32
	m, left := 0, 0
	for _, x := range nums {
		first.add(x, mul1)
	}
	for i, x := range nums { // branch-free: keep i if the filter may contain its complement
		cand[m] = int32(i)
		m += first.has(target-x, mul1)
	}

	for _, i := range cand[:m] {
		second.add(nums[i], mul2)
	}
	for _, i := range cand[:m] {
		cand[left] = i
		left += second.has(target-nums[i], mul2)
	}

	for b := 1; b < left; b++ {
		for a := range b {
			if nums[cand[a]]+nums[cand[b]] == target {
				return []int{int(cand[a]), int(cand[b])}
			}
		}
	}
	return nil
}
