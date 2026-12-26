// @algo The list as one array: compares both ends without waiting for the next pointer (cache misses), no early exit, so SIMD applies
// @in head []int32 = lcValues($)

func isPalindrome(list []int32) bool {
	back := list[len(list)-len(list)/2:]
	differences := int32(0)
	for i, x := range list[:len(back)] {
		differences |= x ^ back[len(back)-1-i]
	}
	return differences == 0
}
