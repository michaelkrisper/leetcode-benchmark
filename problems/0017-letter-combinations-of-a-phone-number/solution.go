var keys = [...]string{"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"}

func letterCombinations(digits string) []string {
	res := []string{}
	if digits == "" {
		return res
	}
	prefix := make([]byte, len(digits))
	var extend func(pos int)
	extend = func(pos int) {
		if pos == len(digits) {
			res = append(res, string(prefix))
			return
		}
		letters := keys[digits[pos]-'0']
		for i := 0; i < len(letters); i++ {
			prefix[pos] = letters[i]
			extend(pos + 1)
		}
	}
	extend(0)
	return res
}
