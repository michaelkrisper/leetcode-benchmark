class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        res = 0
        counts = defaultdict(int)  # sums of the paths from the root to the ancestors
        counts[0] = 1
        stack = [(root, 0)]
        while stack:
            node, total = stack.pop()
            if not node:  # marker: subtree of the node with this sum is done
                counts[total] -= 1
                continue
            total += node.val
            res += counts.get(total - targetSum, 0)
            counts[total] += 1
            stack.append((None, total))
            if node.left:
                stack.append((node.left, total))
            if node.right:
                stack.append((node.right, total))
        return res
