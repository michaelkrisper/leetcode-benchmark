# @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
# @in root = lc.flat($)
class Solution:
    def maxPathSum(self, root: Tuple[List[int], List[int], List[int]]) -> int:
        vals, lefts, rights = root
        gain = [0] * len(vals)  # best path down from the node, at least 0; gain[0] = 0: no node
        best = -10**9
        for i in range(len(vals) - 1, 0, -1):
            left = gain[lefts[i]]
            right = gain[rights[i]]
            val = vals[i]
            if val + left + right > best:
                best = val + left + right
            down = val + (left if left > right else right)
            if down > 0:
                gain[i] = down
        return best
