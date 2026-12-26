func coinChange(coins []int, amount int) int {
	fewest := make([]int, amount+1)
	for i := 1; i <= amount; i++ {
		fewest[i] = amount + 1
	}
	for _, coin := range coins {
		for i := coin; i <= amount; i++ {
			fewest[i] = min(fewest[i], fewest[i-coin]+1)
		}
	}
	if fewest[amount] > amount {
		return -1
	}
	return fewest[amount]
}
