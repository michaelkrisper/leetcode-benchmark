func dailyTemperatures(temperatures []int) []int {
	res := make([]int, len(temperatures))
	stack := make([]int, 0, len(temperatures)) // days still waiting for a warmer one
	for i, t := range temperatures {
		for len(stack) > 0 && temperatures[stack[len(stack)-1]] < t {
			day := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			res[day] = i - day
		}
		stack = append(stack, i)
	}
	return res
}
