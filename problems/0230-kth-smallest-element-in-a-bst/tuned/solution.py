# @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
# @in root = lc.flat($)
class Solution:
    def kthSmallest(self, root: Tuple[List[int], List[int], List[int]], k: int) -> int:
        vals, lefts, rights = root
        size = [0] * len(vals)  # nodes in the subtree; size[0] = 0: no node
        for i in range(len(vals) - 1, 0, -1):
            size[i] = size[lefts[i]] + size[rights[i]] + 1
        i = 1
        while True:
            smaller = size[lefts[i]]
            if k == smaller + 1:
                return vals[i]
            if k <= smaller:
                i = lefts[i]
            else:
                k -= smaller + 1
                i = rights[i]
