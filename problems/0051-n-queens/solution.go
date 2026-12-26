import "strings"

func solveNQueens(n int) [][]string {
	res := [][]string{}
	queens := make([]int, n)
	var place func(row, cols, diag, anti int)
	place = func(row, cols, diag, anti int) {
		if row == n {
			board := make([]string, n)
			for r, c := range queens {
				board[r] = strings.Repeat(".", c) + "Q" + strings.Repeat(".", n-1-c)
			}
			res = append(res, board)
			return
		}
		taken := cols | diag | anti // columns attacked in this row
		for c := 0; c < n; c++ {
			bit := 1 << c
			if taken&bit != 0 {
				continue
			}
			queens[row] = c
			place(row+1, cols|bit, (diag|bit)<<1, (anti|bit)>>1)
		}
	}
	place(0, 0, 0, 0)
	return res
}
