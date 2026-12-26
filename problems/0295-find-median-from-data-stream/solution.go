import (
	"container/heap"
	"sort"
)

type minHeap struct{ sort.IntSlice }

func (h *minHeap) Push(x any) { h.IntSlice = append(h.IntSlice, x.(int)) }

func (h *minHeap) Pop() any {
	n := len(h.IntSlice) - 1
	x := h.IntSlice[n]
	h.IntSlice = h.IntSlice[:n]
	return x
}

type MedianFinder struct {
	small minHeap // smaller half (negated: largest on top), at most one element more
	large minHeap // larger half
}

func Constructor() MedianFinder {
	return MedianFinder{}
}

func (this *MedianFinder) AddNum(num int) {
	heap.Push(&this.small, -num)
	heap.Push(&this.large, -heap.Pop(&this.small).(int))
	if this.large.Len() > this.small.Len() {
		heap.Push(&this.small, -heap.Pop(&this.large).(int))
	}
}

func (this *MedianFinder) FindMedian() float64 {
	if this.small.Len() > this.large.Len() {
		return float64(-this.small.IntSlice[0])
	}
	return float64(this.large.IntSlice[0]-this.small.IntSlice[0]) / 2
}
