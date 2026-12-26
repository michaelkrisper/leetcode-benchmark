// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out words = toStrings($)

type words struct {
	words []uint32 // four characters each, the first len count
	len   int
}

var keys = [8]string{"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"}

func letterCombinations(digits string) words {
	total, size := min(1, len(digits)), 1
	for _, d := range []byte(digits) {
		total *= len(keys[d-'2'])
	}
	res := make([]uint32, total)
	for i, d := range []byte(digits) {
		letters := keys[d-'2']
		first := res[:size]
		for k := len(letters) - 1; k >= 0; k-- {
			letter, to := uint32(letters[k])<<(8*i), res[k*size:][:len(first)]
			for j, w := range first {
				to[j] = w | letter
			}
		}
		size *= len(letters)
	}
	return words{res, len(digits)}
}

func toStrings(w words) []string {
	out := []string{}
	for _, x := range w.words {
		out = append(out, string([]byte{byte(x), byte(x >> 8), byte(x >> 16), byte(x >> 24)}[:w.len]))
	}
	return out
}
