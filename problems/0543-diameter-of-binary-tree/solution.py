class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # level order; backwards, children come before their parents
        nodes = [root]
        parent = [-1]
        for i, node in enumerate(nodes):
            if node.left:
                nodes.append(node.left)
                parent.append(i)
            if node.right:
                nodes.append(node.right)
                parent.append(i)
        height = [0] * len(nodes)
        best = 0
        for i in range(len(nodes) - 1, 0, -1):
            p = parent[i]
            arm = height[i] + 1
            if height[p] + arm > best:
                best = height[p] + arm
            if arm > height[p]:
                height[p] = arm
        return best
