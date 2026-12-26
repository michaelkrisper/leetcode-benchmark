# @algo Level by level like the normal solution, but the tree is lists of indices instead of node objects
# @in root = lc.flat($)
class Solution:
    def levelOrder(self, root: Tuple[List[int], List[int], List[int]]) -> List[List[int]]:
        vals, lefts, rights = root
        res = []
        level = [1] if len(vals) > 1 else []
        while level:
            res.append([vals[i] for i in level])
            following = []
            for i in level:
                left = lefts[i]
                if left:
                    following.append(left)
                right = rights[i]
                if right:
                    following.append(right)
            level = following
        return res
