// @algo Checks blocks of 64 days with SIMD for a better profit; almost all are skipped
// @in prices []int32 = lcInt32s($)

import "simd/archsimd"

func maxProfit(prices []int32) int {
	low, best := int32(1<<30), int32(0)
	for ; len(prices) >= 64; prices = prices[64:] {
		lows := archsimd.LoadInt32x8(prices)
		highs := lows
		for i := 8; i < 64; i += 8 {
			p := archsimd.LoadInt32x8(prices[i:])
			lows, highs = lows.Min(p), highs.Max(p)
		}
		var l, h [8]int32
		lows.StoreArray(&l)
		highs.StoreArray(&h)
		blockLow := min(l[0], l[1], l[2], l[3], l[4], l[5], l[6], l[7])
		high := max(h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7])
		if high-min(low, blockLow) > best {
			low, best = scan(prices[:64], low, best)
		}
		low = min(low, blockLow)
	}
	_, best = scan(prices, low, best)
	return int(best)
}

func scan(prices []int32, low, best int32) (int32, int32) {
	for _, p := range prices {
		low = min(low, p)
		best = max(best, p-low)
	}
	return low, best
}
