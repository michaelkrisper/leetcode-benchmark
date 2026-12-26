// @algo Digits as bytes: one 64-bit addition adds 8 digits, adding 246 per byte makes the carry ripple by itself; one memory block instead of a node per digit
// @in l1 *digits = toDigits($)
// @in l2 *digits = toDigits($)
// @out *digits = toNodes($)

type digits struct {
	words [13]uint64 // 8 digits each, one per byte, lowest first, then zeros
	size  int
}

func toDigits(head *ListNode) *digits {
	d := &digits{}
	for _, x := range lcValues(head) {
		d.words[d.size/8] |= uint64(x) << (d.size % 8 * 8)
		d.size++
	}
	return d
}

func toNodes(d *digits) *ListNode {
	vals := make([]int32, d.size)
	for i := range vals {
		vals[i] = int32(d.words[i/8] >> (i % 8 * 8) & 255)
	}
	return lcMakeList(vals)
}

func addTwoNumbers(l1 *digits, l2 *digits) *digits {
	const each = 0x0101010101010101
	size := max(l1.size, l2.size)
	sum := &digits{}
	carry := uint64(0)
	for i := range sum.words {
		s := l1.words[i] + l2.words[i] + carry + 246*each // a byte overflows if its sum is at least 10
		carry = 0
		if s < 246*each {
			carry = 1
		}
		sum.words[i] = s - (s>>7&each)*246 // the others are 246 too large
	}
	sum.size = size + int(sum.words[size>>3]>>(size&7*8)&1)
	return sum
}
