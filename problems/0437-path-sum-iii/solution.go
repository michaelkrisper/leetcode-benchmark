func pathSum(root *TreeNode, targetSum int) int {
	type entry struct {
		node *TreeNode
		sum  int
	}
	res := 0
	counts := map[int]int{0: 1} // sums of the paths from the root to the ancestors
	stack := []entry{{root, 0}}
	for len(stack) > 0 {
		node, sum := stack[len(stack)-1].node, stack[len(stack)-1].sum
		stack = stack[:len(stack)-1]
		if node == nil { // marker: subtree of the node with this sum is done
			counts[sum]--
			continue
		}
		sum += node.Val
		res += counts[sum-targetSum]
		counts[sum]++
		stack = append(stack, entry{nil, sum})
		if node.Left != nil {
			stack = append(stack, entry{node.Left, sum})
		}
		if node.Right != nil {
			stack = append(stack, entry{node.Right, sum})
		}
	}
	return res
}
