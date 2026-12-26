func maxProfit(prices []int) int {
	lowest, best := prices[0], 0
	for _, p := range prices {
		lowest = min(lowest, p)
		best = max(best, p-lowest)
	}
	return best
}
