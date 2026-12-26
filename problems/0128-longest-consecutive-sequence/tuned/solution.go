// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
// @in nums []int32 = lcInt32s($)

var buf1, buf2 [100000]uint32 // kept between calls

func longestConsecutive(nums []int32) int {
	if len(nums) == 0 {
		return 0
	}
	from, to := buf1[:len(nums)], buf2[:len(nums)]
	var count [3][2048]int32
	for i, v := range nums {
		x := uint32(v) ^ 1<<31 // negative numbers first
		from[i] = x
		count[0][x&2047]++
		count[1][x>>11&2047]++
		count[2][x>>22]++
	}
	for d := range count {
		at, shift, sum := &count[d], uint(11*d), int32(0)
		for v, c := range at {
			at[v] = sum
			sum += c
		}
		for _, x := range from {
			v := x >> (shift & 31) & 2047
			to[at[v]] = x
			at[v]++
		}
		from, to = to, from
	}
	run, best, last := uint32(1), uint32(1), from[0]
	for _, x := range from[1:] {
		diff := x - last
		last = x
		run += diff
		if diff > 1 {
			run = 1
		}
		best = max(best, run)
	}
	return int(best)
}
