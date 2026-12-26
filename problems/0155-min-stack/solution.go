type MinStack struct {
	vals []int
	mins []int // mins[i] = minimum of vals[0..i]
}

func Constructor() MinStack {
	return MinStack{}
}

func (this *MinStack) Push(val int) {
	low := val
	if n := len(this.mins); n > 0 {
		low = min(val, this.mins[n-1])
	}
	this.vals = append(this.vals, val)
	this.mins = append(this.mins, low)
}

func (this *MinStack) Pop() {
	this.vals = this.vals[:len(this.vals)-1]
	this.mins = this.mins[:len(this.mins)-1]
}

func (this *MinStack) Top() int {
	return this.vals[len(this.vals)-1]
}

func (this *MinStack) GetMin() int {
	return this.mins[len(this.mins)-1]
}
