# @algo Same as the normal solution: with the tree as index lists the loop was 6 % slower
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # level by level: recursion could get 10^4 calls deep
        depth = 0
        level = [root] if root else []
        while level:
            depth += 1
            following = []
            for node in level:
                if node.left:
                    following.append(node.left)
                if node.right:
                    following.append(node.right)
            level = following
        return depth
