# @algo Level by level like the normal solution, but the tree is lists of indices instead of node objects
# @in root = lc.flat($)
class Solution:
    def maxDepth(self, root: Tuple[List[int], List[int], List[int]]) -> int:
        _, lefts, rights = root
        depth = 0
        level = [1] if len(lefts) > 1 else []
        while level:
            depth += 1
            following = []
            for node in level:
                left = lefts[node]
                if left:
                    following.append(left)
                right = rights[node]
                if right:
                    following.append(right)
            level = following
        return depth
