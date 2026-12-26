import "slices"

func groupAnagrams(strs []string) [][]string {
	groups := map[string][]string{}
	for _, s := range strs {
		letters := []byte(s)
		slices.Sort(letters)
		key := string(letters)
		groups[key] = append(groups[key], s)
	}
	res := make([][]string, 0, len(groups))
	for _, group := range groups {
		res = append(res, group)
	}
	return res
}
