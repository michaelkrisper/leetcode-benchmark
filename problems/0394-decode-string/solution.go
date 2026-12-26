func decodeString(s string) string {
	type group struct{ start, times int }
	out := []byte{}
	open := []group{}
	count := 0
	for i := 0; i < len(s); i++ {
		switch c := s[i]; {
		case '0' <= c && c <= '9':
			count = 10*count + int(c-'0')
		case c == '[':
			open = append(open, group{len(out), count})
			count = 0
		case c == ']':
			g := open[len(open)-1]
			open = open[:len(open)-1]
			end := len(out)
			for k := 1; k < g.times; k++ {
				out = append(out, out[g.start:end]...)
			}
		default:
			out = append(out, c)
		}
	}
	return string(out)
}
