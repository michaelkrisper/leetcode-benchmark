// @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
// @in nums []int32 = lcInt32s($)
// @out []lcNode = lcMakeTree($)

var part [10001]struct{ from, size uint16 } // numbers of the subtree; 0 = no node

func sortedArrayToBST(nums []int32) []lcNode {
	tree := make([]lcNode, len(nums)+1)
	part[1].from, part[1].size = 0, uint16(len(nums))
	for i := 1; i < len(tree); i++ {
		p := part[i]
		smaller, left, right := p.size/2, uint16(0), uint16(0)
		larger := p.size - 1 - smaller
		if smaller > 0 {
			left = uint16(i + 1)
			part[left].from, part[left].size = p.from, smaller
		}
		if larger > 0 {
			right = uint16(i+1) + smaller
			part[right].from, part[right].size = p.from+smaller+1, larger
		}
		tree[i] = lcNode{nums[p.from+smaller], left, right}
	}
	return tree
}
