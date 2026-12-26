import "slices"

func permute(nums []int) [][]int {
	res := [][]int{}
	var place func(pos int)
	place = func(pos int) {
		if pos == len(nums) {
			res = append(res, slices.Clone(nums))
			return
		}
		for i := pos; i < len(nums); i++ {
			nums[pos], nums[i] = nums[i], nums[pos]
			place(pos + 1)
			nums[pos], nums[i] = nums[i], nums[pos]
		}
	}
	place(0)
	return res
}
