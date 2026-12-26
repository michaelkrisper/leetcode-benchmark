// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
import "math/bits"

const lim, size = 100000, 2*lim + 1

type MedianFinder struct {
	count         []uint16 // of each number + lim
	exists        []uint64
	n, low, below int // low: lower median, below: how many numbers are smaller
}

func Constructor() MedianFinder {
	return MedianFinder{count: make([]uint16, size), exists: make([]uint64, size/64+1)}
}

func (m *MedianFinder) next(x int) int {
	x++
	w := x >> 6
	word := m.exists[w] & (^uint64(0) << (x & 63))
	for word == 0 {
		w++
		word = m.exists[w]
	}
	return w<<6 + bits.TrailingZeros64(word)
}

func (m *MedianFinder) previous(x int) int {
	w := x >> 6
	word := m.exists[w] & (1<<(x&63) - 1)
	for word == 0 {
		w--
		word = m.exists[w]
	}
	return w<<6 + bits.Len64(word) - 1
}

func (m *MedianFinder) AddNum(num int) {
	x := num + lim
	m.count[x]++
	m.exists[x>>6] |= 1 << (x & 63)
	m.n++
	if m.n == 1 {
		m.low = x
		return
	}
	if x < m.low {
		m.below++
	}
	middle, same := (m.n-1)>>1, int(m.count[m.low])
	if m.below > middle {
		m.low = m.previous(m.low)
		m.below -= int(m.count[m.low])
	} else if m.below+same <= middle {
		m.below += same
		m.low = m.next(m.low)
	}
}

func (m *MedianFinder) FindMedian() float64 {
	high := m.low
	if m.n&1 == 0 && m.below+int(m.count[m.low]) <= m.n>>1 {
		high = m.next(m.low)
	}
	return float64(m.low+high)/2 - lim
}
