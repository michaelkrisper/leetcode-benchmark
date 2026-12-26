class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = root.val
        gains = []  # best downward path sum (at least 0) of every finished subtree
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if not node:
                gains.append(0)
            elif not done:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
            else:
                right = gains.pop()
                left = gains.pop()
                best = max(best, node.val + left + right)
                gains.append(max(0, node.val + max(left, right)))
        return best
