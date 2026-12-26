# @algo Same as the normal solution: the detour over lists of indices was not faster
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        return self.isMirror(root.left, root.right)

    def isMirror(self, a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if not a or not b:
            return a is b
        return a.val == b.val and self.isMirror(a.left, b.right) and self.isMirror(a.right, b.left)
