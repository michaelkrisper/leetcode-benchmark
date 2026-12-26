// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root []lcNode = lcFlat($)

func pathSum(tree []lcNode, targetSum int) int {
	var depth [1024]uint16 // 0 = no node
	var sums [1025]int     // sums[d]: sum of the first d nodes on the path to the current one
	res := 0
	for i := 1; i < len(tree); i++ {
		node, d := tree[i], int(depth[i&1023]&1023)
		sum := sums[d] + int(node.val)
		start := sum - targetSum
		for _, s := range sums[:d+1] {
			if s == start {
				res++
			}
		}
		sums[d+1] = sum
		depth[node.left&1023] = uint16(d + 1)
		depth[node.right&1023] = uint16(d + 1)
	}
	return res
}
