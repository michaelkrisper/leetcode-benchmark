class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # in-order values must increase; iterative because the tree can be 10^4 levels deep
        prev = float("-inf")
        stack = []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            if cur.val <= prev:
                return False
            prev = cur.val
            cur = cur.right
        return True
