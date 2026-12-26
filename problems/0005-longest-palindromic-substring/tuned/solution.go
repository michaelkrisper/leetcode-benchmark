// @algo Manacher: uses the symmetry of palindromes already found, linear instead of quadratic
func longestPalindrome(s string) string {
	n, start, best := len(s), 0, 0
	var arm [1000]int32 // matching letters on each side of the center
	for even := range 2 {
		l, r := 0, -1 // palindrome that reaches furthest to the right
		for i := 0; i < n && 2*(n-i)-1+even > best; i++ {
			k := 1 - even
			if i <= r {
				k = min(int(arm[l+r-i+even]), r-i+1)
			}
			for i-k-even >= 0 && i+k < n && s[i-k-even] == s[i+k] {
				k++
			}
			arm[i] = int32(k)
			if i+k-1 > r {
				l, r = i-k+1-even, i+k-1
				if r-l+1 > best {
					start, best = l, r-l+1
				}
			}
		}
	}
	return s[start : start+best]
}
