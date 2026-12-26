# @algo In order with its own stack like the normal solution, but the tree is lists of indices instead of node objects
# @in root = lc.flat($)
class Solution:
    def isValidBST(self, root: Tuple[List[int], List[int], List[int]]) -> bool:
        vals, lefts, rights = root
        stack = []
        previous = -math.inf
        node = 1
        while True:
            while node:
                stack.append(node)
                node = lefts[node]
            if not stack:
                return True
            node = stack.pop()
            val = vals[node]
            if val <= previous:
                return False
            previous = val
            node = rights[node]
