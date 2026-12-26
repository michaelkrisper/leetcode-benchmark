# @algo Same as the normal solution: the detour over lists of indices was not faster
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        level = [root] if root else []
        while level:
            res.append(level[-1].val)
            following = []
            for node in level:
                if node.left:
                    following.append(node.left)
                if node.right:
                    following.append(node.right)
            level = following
        return res
