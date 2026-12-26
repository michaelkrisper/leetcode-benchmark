import "slices"

func partition(s string) [][]string {
	n := len(s)
	pal := make([][]bool, n)
	for i := n - 1; i >= 0; i-- {
		pal[i] = make([]bool, n)
		for j := i; j < n; j++ {
			pal[i][j] = s[i] == s[j] && (j-i < 2 || pal[i+1][j-1])
		}
	}
	res := [][]string{}
	path := []string{}
	var extend func(start int)
	extend = func(start int) {
		if start == n {
			res = append(res, slices.Clone(path))
			return
		}
		for end := start; end < n; end++ {
			if pal[start][end] {
				path = append(path, s[start:end+1])
				extend(end + 1)
				path = path[:len(path)-1]
			}
		}
	}
	extend(0)
	return res
}
