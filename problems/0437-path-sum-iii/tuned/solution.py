# @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are in a list, list.count (C code) finds the matching ones, instead of a dict and recursion
# @in root = lc.flat($)
class Solution:
    def pathSum(self, root: Tuple[List[int], List[int], List[int]], targetSum: int) -> int:
        vals, lefts, rights = root
        n = len(vals)
        depth = [0] * n  # 0 = no node
        sums = [0]  # sums[d]: sum of the first d nodes on the path to the current one
        res = 0
        for i in range(1, n):
            d = depth[i]
            total = sums[d] + vals[i]
            d += 1
            del sums[d:]
            res += sums.count(total - targetSum)
            sums.append(total)
            depth[lefts[i]] = d
            depth[rights[i]] = d
        return res
