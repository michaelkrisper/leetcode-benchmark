class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root = TreeNode(preorder[0])
        stack = [root]  # nodes whose right subtree is still open
        j = 0
        for i in range(1, len(preorder)):
            node = TreeNode(preorder[i])
            parent = stack[-1]
            if parent.val != inorder[j]:
                parent.left = node
            else:
                while stack and stack[-1].val == inorder[j]:
                    parent = stack.pop()
                    j += 1
                parent.right = node
            stack.append(node)
        return root
